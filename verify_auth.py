import os
import django
from django.test import Client
from django.test.utils import setup_test_environment

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()
setup_test_environment()

from django.contrib.auth import get_user_model

User = get_user_model()

def verify_auth():
    print("Starting verification...")
    client = Client()

    # 1. Register User
    print("\n1. Testing Registration...")
    email = "test@example.com"
    password = "securepassword123"
    response = client.post('/register/', {'email': email, 'password1': password, 'password2': password})
    
    # Check if user exists
    try:
        user = User.objects.get(email=email)
        print("   [PASS] User created successfully.")
    except User.DoesNotExist:
        print("   [FAIL] User not created.")
        if response.context and 'form' in response.context:
             print(f"   Errors: {response.context['form'].errors}")
             print(f"   Fields: {response.context['form'].fields.keys()}")
        else:
             print(f"   Response status: {response.status_code}")
             print(f"   Response content: {response.content.decode()[:200]}")
        return

    # 2. Verify Password Hashing
    print("\n2. Verifying Password Hashing...")
    if user.password.startswith('bcrypt'):
        print(f"   [PASS] Password is hashed with bcrypt: {user.password[:20]}...")
    else:
        print(f"   [FAIL] Password is NOT hashed with bcrypt: {user.password[:20]}...")

    # 3. Login with Correct Credentials
    print("\n3. Testing Login (Correct Credentials)...")
    response = client.post('/login/', {'username': email, 'password': password})
    if response.status_code == 302 and response.url == '/home/':
        print("   [PASS] Login successful, redirected to home.")
    else:
        print(f"   [FAIL] Login failed. Status: {response.status_code}, URL: {response.url}")

    # 4. Login with Incorrect Credentials
    print("\n4. Testing Login (Incorrect Credentials)...")
    response = client.post('/login/', {'username': email, 'password': 'wrongpassword'})
    if response.status_code == 200 and 'Invalid username or password' in response.content.decode():
        print("   [PASS] Login failed as expected with error message.")
    else:
        print(f"   [FAIL] Login did not fail as expected. Status: {response.status_code}")

if __name__ == '__main__':
    # Clean up previous runs
    try:
        User.objects.get(email="test@example.com").delete()
    except User.DoesNotExist:
        pass
    verify_auth()
