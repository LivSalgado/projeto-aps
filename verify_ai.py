import os
import django
from unittest.mock import MagicMock, patch
from django.test import Client
from django.test.utils import setup_test_environment

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()
setup_test_environment()

from cats.models import Shelter, Cat

def verify_ai_matcher():
    print("Starting AI Matcher Verification...")
    client = Client()

    # Setup: Create a cat to match
    shelter, _ = Shelter.objects.get_or_create(
        name='AI Shelter',
        defaults={'address': 'AI St', 'phone_number': '000', 'owner_name': 'AI', 'city': 'AI City'}
    )
    cat, _ = Cat.objects.get_or_create(
        name='Luna',
        defaults={'color': 'Black', 'breed': 'Bombay', 'coat': 'Short', 'age': 2, 'shelter': shelter}
    )
    print("   [SETUP] Created/Found 'Luna' for matching.")

    # 1. Test View Load
    print("\n1. Testing Matcher Page Load...")
    response = client.get('/cats/match/')
    if response.status_code == 200:
        print("   [PASS] Matcher page loaded successfully.")
    else:
        print(f"   [FAIL] Matcher page failed to load. Status: {response.status_code}")

    # 2. Test Matching Logic (Mocked)
    print("\n2. Testing Matching Logic (Mocked AI)...")
    
    # Mock the AI service to return our cat
    with patch('cats.views.find_best_cat') as mock_find:
        mock_find.return_value = (cat, None)
        
        response = client.post('/cats/match/', {'preference': 'I want a black cat'})
        
        if response.status_code == 200:
            content = response.content.decode()
            if 'We found a match!' in content and 'Luna' in content:
                print("   [PASS] View correctly displays the matched cat.")
            else:
                print("   [FAIL] View did not display the matched cat.")
        else:
            print(f"   [FAIL] POST request failed. Status: {response.status_code}")

    # 3. Test Error Handling (Mocked)
    print("\n3. Testing Error Handling...")
    with patch('cats.views.find_best_cat') as mock_find:
        mock_find.return_value = (None, "AI is busy")
        
        response = client.post('/cats/match/', {'preference': 'Any cat'})
        
        if response.status_code == 200:
            content = response.content.decode()
            if 'AI is busy' in content:
                print("   [PASS] View correctly displays error message.")
            else:
                print("   [FAIL] View did not display error message.")
        else:
            print(f"   [FAIL] POST request failed. Status: {response.status_code}")

if __name__ == '__main__':
    verify_ai_matcher()
