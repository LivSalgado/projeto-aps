from django.urls import path
from .views import (
    ShelterListView, ShelterCreateView, ShelterUpdateView, ShelterDeleteView,
    CatListView, CatCreateView, CatUpdateView, CatDeleteView, CatMatcherView
)

urlpatterns = [
    path('shelters/', ShelterListView.as_view(), name='shelter_list'),
    path('shelters/add/', ShelterCreateView.as_view(), name='shelter_add'),
    path('shelters/<int:pk>/edit/', ShelterUpdateView.as_view(), name='shelter_edit'),
    path('shelters/<int:pk>/delete/', ShelterDeleteView.as_view(), name='shelter_delete'),
    path('cats/', CatListView.as_view(), name='cat_list'),
    path('cats/add/', CatCreateView.as_view(), name='cat_add'),
    path('cats/<int:pk>/edit/', CatUpdateView.as_view(), name='cat_edit'),
    path('cats/<int:pk>/delete/', CatDeleteView.as_view(), name='cat_delete'),
    path('cats/match/', CatMatcherView.as_view(), name='cat_match'),
]
