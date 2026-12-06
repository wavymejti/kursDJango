from django.db import models


# Create your models here.
class Autor(models.Model):
    imie = models.CharField(max_length = 50)
    nazwisko = models.CharField(max_length = 50)

    class Meta:
        verbose_name_plural = "Autorzy"
        ordering = ["nazwisko"]

    def __str__(self):
        return f"{self.imie} {self.nazwisko}"

class Ksiazka(models.Model):
    tytul = models.CharField(max_length=200)
    rok = models.PositiveIntegerField()
    autor = models.ForeignKey(Autor, on_delete=models.PROTECT, related_name="ksiazki")
    dostepna = models.BooleanField(default=True)

    def __str__(self):
        return self.tytul

class Czytelnik(models.Model):
    imie = models.CharField(max_length=50)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.imie


class Wypozyczenie(models.Model):
    ksiazka = models.ForeignKey(Ksiazka, on_delete=models.PROTECT, related_name="wypozyczenia")
    czytelnik = models.ForeignKey(Czytelnik, on_delete=models.PROTECT, related_name="wypozyczenia")
    data_wypozyczenia = models.DateField(auto_now_add=True)
    data_zwrotu = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.ksiazka} → {self.czytelnik}"