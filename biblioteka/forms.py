from datetime import date

from django import forms

from .models import Autor, Czytelnik, Ksiazka

class KsiazkaForm(forms.ModelForm):
    class Meta:
        model = Ksiazka
        fields = ["tytul", "rok", "autor"]
        labels = {"tytul": "Tytuł", "rok":"Rok wydania"}

    def clean_rok(self):
        rok = self.cleaned_data["rok"]
        if rok > date.today().year:
            raise forms.ValidationError("Rok wydania nie moze być w przyszłości")
        return rok

class AutorForm(forms.ModelForm):
    class Meta:
        model = Autor
        fields = ["imie", "nazwisko"]

class WypozyczenieForm(forms.Form):
    czytelnik = forms.ModelChoiceField(queryset=Czytelnik.objects.order_by("imie"))