from django.shortcuts import render
from django.http import HttpResponse

KSIAZKI = [
    {"id": 1, "tytul": "Solaris", "autor": "Stanisław Lem", "rok": 1961, "dostepna": False},
    {"id": 2, "tytul": "Cyberiada", "autor": "Stanisław Lem", "rok": 1965, "dostepna": False},
    {"id": 3, "tytul": "Niezwyciężony", "autor": "Stanisław Lem", "rok": 1964, "dostepna": True},
    {"id": 4, "tytul": "Bieguni", "autor": "Olga Tokarczuk", "rok": 2007, "dostepna": False},
    {"id": 5, "tytul": "Księgi Jakubowe", "autor": "Olga Tokarczuk", "rok": 2014, "dostepna": True},
]

# Create your views here.
def strona_glowna(request):
    kontekst = {
        "imie":"Ala",
        "ksiazki": ["Soalris", "Cyberiada", "Bieguni"],
    }
    return render(request, "biblioteka/strona_glowna.html", kontekst)
def ksiazki(request):
    return render(request, "biblioteka/ksiazki.html", {"ksiazki":KSIAZKI})

def ksiazka(request, numer):
    for k in KSIAZKI:
        if k["id"] == numer:
            return render(request, "biblioteka/ksiazka.html", {ksiazka:k})


def o_nas(request):
    return HttpResponse("Biblioteka miejsca, otwarta od 9 do 17")

def powitanie(request, imie):
    return HttpResponse(f"Czesc, {imie}")