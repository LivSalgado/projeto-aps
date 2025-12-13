import os
import django
from django.test import Client
from django.test.utils import setup_test_environment

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()
setup_test_environment()

from cats.models import Shelter, Cat

def verify_crud():
    print("Starting CRUD Verification...")
    client = Client()

    # Setup: Create initial data
    shelter = Shelter.objects.create(
        name='Test Shelter',
        address='123 Test St',
        phone_number='555-1234',
        owner_name='Tester',
        city='Test City'
    )
    cat = Cat.objects.create(
        name='Test Cat',
        color='White',
        breed='Persian',
        coat='Long',
        age=5,
        shelter=shelter
    )
    print("   [SETUP] Created initial Shelter and Cat.")

    # 1. Test Update Shelter
    print("\n1. Testing Shelter Update...")
    response = client.post(f'/shelters/{shelter.pk}/edit/', {
        'name': 'Updated Shelter',
        'address': '123 Test St',
        'phone_number': '555-1234',
        'owner_name': 'Tester',
        'city': 'Test City'
    })
    if response.status_code == 302:
        shelter.refresh_from_db()
        if shelter.name == 'Updated Shelter':
            print("   [PASS] Shelter updated successfully.")
        else:
            print(f"   [FAIL] Shelter name not updated. Got: {shelter.name}")
    else:
        print(f"   [FAIL] Shelter update request failed. Status: {response.status_code}")

    # 2. Test Update Cat
    print("\n2. Testing Cat Update...")
    response = client.post(f'/cats/{cat.pk}/edit/', {
        'name': 'Updated Cat',
        'color': 'White',
        'breed': 'Persian',
        'coat': 'Long',
        'age': 6,
        'shelter': shelter.pk
    })
    if response.status_code == 302:
        cat.refresh_from_db()
        if cat.name == 'Updated Cat' and cat.age == 6:
            print("   [PASS] Cat updated successfully.")
        else:
            print(f"   [FAIL] Cat not updated correctly. Name: {cat.name}, Age: {cat.age}")
    else:
        print(f"   [FAIL] Cat update request failed. Status: {response.status_code}")

    # 3. Test Delete Cat
    print("\n3. Testing Cat Delete...")
    response = client.post(f'/cats/{cat.pk}/delete/')
    if response.status_code == 302:
        if not Cat.objects.filter(pk=cat.pk).exists():
            print("   [PASS] Cat deleted successfully.")
        else:
            print("   [FAIL] Cat still exists in database.")
    else:
        print(f"   [FAIL] Cat delete request failed. Status: {response.status_code}")

    # 4. Test Delete Shelter
    print("\n4. Testing Shelter Delete...")
    response = client.post(f'/shelters/{shelter.pk}/delete/')
    if response.status_code == 302:
        if not Shelter.objects.filter(pk=shelter.pk).exists():
            print("   [PASS] Shelter deleted successfully.")
        else:
            print("   [FAIL] Shelter still exists in database.")
    else:
        print(f"   [FAIL] Shelter delete request failed. Status: {response.status_code}")

if __name__ == '__main__':
    verify_crud()
