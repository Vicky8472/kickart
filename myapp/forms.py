from django import forms
from .models import Shoe

class ShoeForm(forms.ModelForm):
    class Meta:
        model = Shoe
        fields = ['shoe_name', 'shoe_desc', 'price', 'image', 'category', 'url']
        widgets = {
            'shoe_desc': forms.Textarea(attrs={'rows': 4}),
        }
