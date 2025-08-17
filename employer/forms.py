from django import forms
from .models import Employer

class EmployerForm(forms.ModelForm):
    class Meta:
        model = Employer
        fields = ['nom', 'email','poste','salaire']
        widgets = {
            'nom': forms.TextInput(attrs={
                'class': 'input input-bordered w-full max-w-xs input w-full',
                'placeholder': 'Nom'
            }),
             'email': forms.TextInput(attrs={
                'class': 'input input-bordered w-full max-w-xs input w-full',
                'placeholder': 'email'
            }),
             'poste': forms.TextInput(attrs={
                'class': 'input input-bordered w-full max-w-xs input w-full',
                'placeholder': 'poste'
            }),
             'salaire': forms.TextInput(attrs={
                'class': 'input input-bordered w-full max-w-xs input w-full',
                'placeholder': 'salaire'
            }),
            
        }


       