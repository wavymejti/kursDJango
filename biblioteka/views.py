from django.shortcuts import render, get_object_or_404, redirect

from django.db.models import Count, ProtectedError, Q

from .forms import KsiazkaForm, AutorForm

from .models import Autor, Czytelnik, Ksiazka

from django.http import HttpResponse


# Create your views here.
def dodaj_ksiazke(request):
    if request.method == "POST":
        form = KsiazkaForm(request.POST)
        if form.is_valid():
            ksiazka = form.save()
            return redirect("biblioteka:ksiazka", ksiazka.id)
    else:
        form = KsiazkaForm()
    return render(request, "biblioteka/formularz.html", {"form": form, "naglowek": "dodaj ksiazke"})

def edytuj_ksiazke(request, numer):
    ksiazka = get_object_or_404(Ksiazka, id=numer)
    if request.method == "POST":
        form = KsiazkaForm(request.POST, instance=ksiazka)
        if form.is_valid():
            form.save()
            return redirect("biblioteka:ksiazka", ksiazka.id)
    else:
        form = KsiazkaForm(instance=ksiazka)
    return render(request, "biblioteka/formularz.html", {"form": form, "naglowek": f"edytuj: {ksiazka.tytul}"})

def usun_ksiazke(request, numer):
    ksiazka = get_object_or_404(Ksiazka, id=numer)
    if request.method == "POST":
        try:
            ksiazka.delete()
        except ProtectedError:
            return render(request, "biblioteka/usun.html",
                          {"obiekt": ksiazka, "blad": "Nie można usunąć: książka ma historię wypożyczeń."})
        return redirect("biblioteka:ksiazki")
    return render(request, "biblioteka/usun.html", {"obiekt": ksiazka})


def dodaj_autora(request):
    if request.method == "POST":
        form = AutorForm(request.POST)
        if form.is_valid():
            autor = form.save()
            return redirect("biblioteka:autor", autor.id)
    else:
        form = AutorForm()
    return render(request, "biblioteka/formularz.html", {"form": form, "naglowek": "Dodaj autora"})

def strona_glowna(request):
    kontekst = {
        "imie":"Ala",
        "ksiazki": ["Solaris", "Cyberiada", "Bieguni"],
    }
    return render(request, "biblioteka/strona_glowna.html", kontekst)

def ksiazki(request):
    ksiazki = Ksiazka.objects.select_related("autor")
    return render(request, "biblioteka/ksiazki.html", {"ksiazki":ksiazki})

def ksiazka(request, numer):
    ksiazka = get_object_or_404(Ksiazka, id=numer)
    return render(request, "biblioteka/ksiazka.html", {"ksiazka":ksiazka})


def o_nas(request):
    return HttpResponse("Biblioteka miejsca, otwarta od 9 do 17")

def powitanie(request, imie):
    return HttpResponse(f"Czesc, {imie}")