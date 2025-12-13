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

class CatMatcherForm(forms.Form):
    preference = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 3, 'class': 'form-control', 'placeholder': 'Descreva seu gato ideal (ex: gatinho brincalhão, adulto calmo)...'}),
        label='O que você está procurando?'
    )
