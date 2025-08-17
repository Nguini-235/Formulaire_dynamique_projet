
from django.contrib import admin
from django.urls import path
from . import views
urlpatterns = [
    path('', view=views.liste_employers, name='liste_employers'), 
    path('ajouter/', view=views.ajouter_employer, name='ajouter_employer'), 
    path('modifier/<int:id>/', view=views.modifier_employer, name='modifier_employer'),
    path('supprimer/<int:id>/', views.supprimer_employer, name='supprimer_employer'),
]
     
