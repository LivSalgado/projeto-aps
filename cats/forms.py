from django import forms
from .models import Shelter, Cat

class ShelterForm(forms.ModelForm):
    class Meta:
        model = Shelter
        fields = ['name', 'address', 'phone_number', 'owner_name', 'city']

class CatForm(forms.ModelForm):
    class Meta:
        model = Cat
        fields = ['name', 'color', 'breed', 'coat', 'age', 'shelter']
