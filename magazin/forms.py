from django import forms
from .models import Oluvchi, Sotuvchi, Mahsulot


class OluvchiForm(forms.ModelForm):
    class Meta:
        model = Oluvchi
        fields = ('ism', 'yosh', 'email')

class SotuvchiForm(forms.ModelForm):
    class Meta:
        model = Sotuvchi
        fields = ('ism', 'yosh', 'familya', 'email')

class MahsulotForm(forms.ModelForm):
    class Meta:
        model = Mahsulot
        fields = ('nom', 'narh', 'rang', 'oluvchi', 'sotuvchi')