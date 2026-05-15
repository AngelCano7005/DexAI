from django import forms
from .models import BirdPrediction

class BirdImageForm(forms.ModelForm):
    class Meta:
        model = BirdPrediction
        fields = ['image']
        widgets = {
            'image': forms.ClearableFileInput(attrs={
                'accept': 'image/*',
                'class': 'form-control'
            })
        }
        labels = {
            'image': 'Fotografía del ave'
        }
