from django import forms
from .models import ContactMessage

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nume complet'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Adresa de email'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Mesajul tău'}),
        }
