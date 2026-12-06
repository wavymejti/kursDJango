from django.contrib import admin
from .models import Autor, Czytelnik, Ksiazka, Wypozyczenie
# Register your models here.

@admin.register(Ksiazka)
class KsiazkaAdmin(admin.ModelAdmin):
    list_display = ["tytul", "autor", "rok", "dostepna"]
    list_filter = ["dostepna", "autor"]
    search_fields = ["tytul"]

admin.site.register(Autor)
admin.site.register(Czytelnik)
admin.site.register(Wypozyczenie)