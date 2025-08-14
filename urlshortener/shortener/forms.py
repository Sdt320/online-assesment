from django import forms
from .models import URL
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class URLForm(forms.ModelForm):
    class Meta:
        model = URL
        fields = ['original_url']
        widgets = {
            'original_url': forms.URLInput(attrs={
                'placeholder': 'Enter your long URL...',
                'class': 'form-control'
            })
        }


class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'password1', 'password2')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].help_text = None  # Remove help text
            self.fields[field].widget.attrs.update({'class': 'form-control'})
