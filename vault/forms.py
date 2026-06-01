from django import forms
from .models import Password

class PasswordForm(forms.ModelForm):
    class Meta:
        model = Password
        fields = ['site_name', 'username', 'password', 'notes']
        widgets = {
            'password': forms.PasswordInput(render_value=True),
            'notes': forms.Textarea(attrs={'rows': 3}),
        }