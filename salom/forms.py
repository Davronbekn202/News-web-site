from django import forms
from .models import Lite

class Postform(forms.ModelForm):
    class Meta:
        model = Lite
        fields = [
            'title',
            'description',
            'is_active',
            'photo'
            ]
