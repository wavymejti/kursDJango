# Dane startowe biblioteki. Uruchom: python manage.py shell < dane.py
from biblioteka.models import Autor, Czytelnik, Ksiazka, Wypozyczenie

Wypozyczenie.objects.all().delete()
Ksiazka.objects.all().delete()
Autor.objects.all().delete()
Czytelnik.objects.all().delete()

lem = Autor.objects.create(id=1, imie="Stanisław", nazwisko="Lem")
tokarczuk = Autor.objects.create(id=2, imie="Olga", nazwisko="Tokarczuk")

solaris = Ksiazka.objects.create(id=1, tytul="Solaris", rok=1961, autor=lem)
cyberiada = Ksiazka.objects.create(id=2, tytul="Cyberiada", rok=1965, autor=lem)
Ksiazka.objects.create(id=3, tytul="Niezwyciężony", rok=1964, autor=lem)
bieguni = Ksiazka.objects.create(id=4, tytul="Bieguni", rok=2007, autor=tokarczuk)
Ksiazka.objects.create(id=5, tytul="Księgi Jakubowe", rok=2014, autor=tokarczuk)

ala = Czytelnik.objects.create(id=1, imie="Ala", email="ala@example.com")
jan = Czytelnik.objects.create(id=2, imie="Jan", email="jan@example.com")
ewa = Czytelnik.objects.create(id=3, imie="Ewa", email="ewa@example.com")

Wypozyczenie.objects.create(id=1, ksiazka=solaris, czytelnik=ala)
Wypozyczenie.objects.create(id=2, ksiazka=bieguni, czytelnik=jan)
Wypozyczenie.objects.create(id=3, ksiazka=cyberiada, czytelnik=ewa)
Ksiazka.objects.filter(id__in=[1, 2, 4]).update(dostepna=False)

print("Dane gotowe:", Autor.objects.count(), "autorów,", Ksiazka.objects.count(), "książek,",
      Czytelnik.objects.count(), "czytelników,", Wypozyczenie.objects.count(), "wypożyczenia.")