from django import forms
from .models import Contact
from django.forms import  TextInput
class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = '__all__'
        widgets = {
            'surname': TextInput(attrs={
                'class': 'surname',
                'placeholder': 'Введите Фамилию'
            }),
            'name': TextInput(attrs={
                'class': 'name',
                'placeholder': 'Введите Имя'
            }),
            'phone_number': TextInput(attrs={
                'class': 'phone',
                'placeholder': 'Введите телефон'
            }),
            'messenger': TextInput(attrs={
                'class': 'messenger',
                'placeholder': 'Введите ссылку, где можно будет с вами связаться'
            }),
        }