from django.views.generic import ListView, CreateView, UpdateView, DeleteView, FormView
from django.urls import reverse_lazy
from .models import Shelter, Cat
from .forms import ShelterForm, CatForm, CatMatcherForm
from .ai_service import find_best_cat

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

class CatMatcherView(FormView):
    template_name = 'cats/cat_match.html'
    form_class = CatMatcherForm
    success_url = reverse_lazy('cat_match')

    def form_valid(self, form):
        preference = form.cleaned_data['preference']
        best_cat, error = find_best_cat(preference)
        
        context = self.get_context_data(form=form)
        if best_cat:
            context['best_cat'] = best_cat
        elif error:
            context['error'] = error
            
        return self.render_to_response(context)
