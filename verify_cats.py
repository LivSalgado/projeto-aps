import os
import django
from django.test import Client
from django.test.utils import setup_test_environment

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()
setup_test_environment()

from cats.models import Shelter, Cat

def verify_cats_app():
    print("Starting Cats App Verification...")
    client = Client()

    # 1. Create Shelter
    print("\n1. Testing Shelter Creation...")
    response = client.post('/shelters/add/', {
        'name': 'Happy Paws',
        'address': '123 Cat St',
        'phone_number': '555-0199',
        'owner_name': 'Jane Doe',
        'city': 'Meowtown'
    })
    
    if response.status_code == 302:
        print("   [PASS] Shelter creation redirected successfully.")
    else:
        print(f"   [FAIL] Shelter creation failed. Status: {response.status_code}")
        if response.context and 'form' in response.context:
             print(f"   Errors: {response.context['form'].errors}")
        return

    try:
        shelter = Shelter.objects.get(name='Happy Paws')
        print("   [PASS] Shelter 'Happy Paws' found in database.")
    except Shelter.DoesNotExist:
        print("   [FAIL] Shelter not found in database.")
        return

    # 2. Create Cat
    print("\n2. Testing Cat Creation...")
    response = client.post('/cats/add/', {
        'name': 'Whiskers',
        'color': 'Black',
        'breed': 'Domestic Shorthair',
        'coat': 'Short',
        'age': 3,
        'shelter': shelter.id
    })

    if response.status_code == 302:
        print("   [PASS] Cat creation redirected successfully.")
    else:
        print(f"   [FAIL] Cat creation failed. Status: {response.status_code}")
        if response.context and 'form' in response.context:
             print(f"   Errors: {response.context['form'].errors}")
        return

    try:
        cat = Cat.objects.get(name='Whiskers')
        print("   [PASS] Cat 'Whiskers' found in database.")
        if cat.shelter == shelter:
            print("   [PASS] Cat is correctly linked to Shelter.")
        else:
            print("   [FAIL] Cat is NOT linked to the correct Shelter.")
    except Cat.DoesNotExist:
        print("   [FAIL] Cat not found in database.")

    # 3. List Views
    print("\n3. Testing List Views...")
    response = client.get('/shelters/')
    if response.status_code == 200 and 'Happy Paws' in response.content.decode():
        print("   [PASS] Shelter list view works and contains created shelter.")
    else:
        print("   [FAIL] Shelter list view failed or missing content.")

    response = client.get('/cats/')
    if response.status_code == 200 and 'Whiskers' in response.content.decode():
        print("   [PASS] Cat list view works and contains created cat.")
    else:
        print("   [FAIL] Cat list view failed or missing content.")

if __name__ == '__main__':
    # Clean up
    Shelter.objects.filter(name='Happy Paws').delete()
    verify_cats_app()
