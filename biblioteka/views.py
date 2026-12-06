from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db import transaction
from django.db.models import Count, ProtectedError, Q
from django.utils import timezone
from .forms import KsiazkaForm, AutorForm, WypozyczenieForm

from .models import Autor, Czytelnik, Ksiazka, Wypozyczenie

from django.http import HttpResponse


# Create your views here.
def zwroc(request, numer):
    ksiazka = get_object_or_404(Ksiazka, id=numer)
    if request.method != "POST":
        return redirect("biblioteka:ksiazka", ksiazka.id)
    wypozyczenie = ksiazka.wypozyczenia.filter(data_zwrotu__isnull=True).first()
    if wypozyczenie is None:
        messages.error(request, f"„{ksiazka}” nie jest wypożyczona.")
    else:
        with transaction.atomic():
            wypozyczenie.data_zwrotu = timezone.localdate()
            wypozyczenie.save()
            ksiazka.dostepna = True
            ksiazka.save()
        messages.success(request, f"Zwrócono „{ksiazka}”.")
    return redirect("biblioteka:ksiazka", ksiazka.id)

def wypozycz(request, numer):
    ksiazka = get_object_or_404(Ksiazka, id=numer)
    if request.method == "POST":
        form = WypozyczenieForm(request.POST)
        if form.is_valid():
            czytelnik = form.cleaned_data["czytelnik"]
            with transaction.atomic():
                Wypozyczenie.objects.create(ksiazka=ksiazka, czytelnik=czytelnik)
                ksiazka.dostepna = False
                ksiazka.save()
            messages.success(request, f"Wypożyczono „{ksiazka}” dla: {czytelnik}.")
            return redirect("biblioteka:ksiazka", ksiazka.id)
    else:
        form = WypozyczenieForm()
    return render(request, "biblioteka/formularz.html", {"form": form, "naglowek": f"Wypożycz: {ksiazka}"})

def czytelnik(request, numer):
    czytelnik = get_object_or_404(Czytelnik, id=numer)
    wypozyczenia = czytelnik.wypozyczenia.select_related("ksiazka").order_by("-data_wypozyczenia", "-id")
    return render(request, "biblioteka/czytelnik.html", {"czytelnik": czytelnik, "wypozyczenia": wypozyczenia})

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