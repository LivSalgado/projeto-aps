import os
import django
from django.test import Client
from django.test.utils import setup_test_environment

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()
setup_test_environment()

def verify_translation():
    print("Starting Translation Verification...")
    client = Client()

    # 1. Home Page
    print("\n1. Testing Home Page...")
    response = client.get('/home/')
    content = response.content.decode()
    if 'Bem-vindo ao App de Gatos' in content:
        print("   [PASS] Home page translated.")
    else:
        print("   [FAIL] Home page translation missing.")

    # 2. Login Page
    print("\n2. Testing Login Page...")
    response = client.get('/login/')
    content = response.content.decode()
    if 'Entrar' in content and 'Não tem uma conta?' in content:
        print("   [PASS] Login page translated.")
    else:
        print("   [FAIL] Login page translation missing.")

    # 3. Shelters List
    print("\n3. Testing Shelters List...")
    response = client.get('/shelters/')
    content = response.content.decode()
    if 'Abrigos' in content and 'Adicionar Novo Abrigo' in content:
        print("   [PASS] Shelters list translated.")
    else:
        print("   [FAIL] Shelters list translation missing.")

    # 4. Cats List
    print("\n4. Testing Cats List...")
    response = client.get('/cats/')
    content = response.content.decode()
    if 'Gatos' in content and 'Adicionar Novo Gato' in content:
        print("   [PASS] Cats list translated.")
    else:
        print("   [FAIL] Cats list translation missing.")

    # 5. Matcher Page
    print("\n5. Testing Matcher Page...")
    response = client.get('/cats/match/')
    content = response.content.decode()
    if 'Encontre seu Gato Ideal' in content and 'Encontrar meu Gato!' in content:
        print("   [PASS] Matcher page translated.")
    else:
        print("   [FAIL] Matcher page translation missing.")

if __name__ == '__main__':
    verify_translation()
