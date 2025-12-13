from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Shelter, Cat
from .forms import ShelterForm, CatForm

class ShelterListView(ListView):
    model = Shelter
    template_name = 'cats/shelter_list.html'
    context_object_name = 'shelters'

class ShelterCreateView(CreateView):
    model = Shelter
    form_class = ShelterForm
    template_name = 'cats/shelter_form.html'
    success_url = reverse_lazy('shelter_list')

class ShelterUpdateView(UpdateView):
    model = Shelter
    form_class = ShelterForm
    template_name = 'cats/shelter_form.html'
    success_url = reverse_lazy('shelter_list')

class ShelterDeleteView(DeleteView):
    model = Shelter
    template_name = 'cats/shelter_confirm_delete.html'
    success_url = reverse_lazy('shelter_list')

class CatListView(ListView):
    model = Cat
    template_name = 'cats/cat_list.html'
    context_object_name = 'cats'

class CatCreateView(CreateView):
    model = Cat
    form_class = CatForm
    template_name = 'cats/cat_form.html'
    success_url = reverse_lazy('cat_list')

class CatUpdateView(UpdateView):
    model = Cat
    form_class = CatForm
    template_name = 'cats/cat_form.html'
    success_url = reverse_lazy('cat_list')

class CatDeleteView(DeleteView):
    model = Cat
    template_name = 'cats/cat_confirm_delete.html'
    success_url = reverse_lazy('cat_list')
