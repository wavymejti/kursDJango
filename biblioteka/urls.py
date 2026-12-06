from django.urls import path
from . import views

app_name = "biblioteka"

urlpatterns = [
    path("", views.strona_glowna, name = "strona_glowna"),
    path("ksiazka/<int:numer>/", views.ksiazka, name = "ksiazka"),
    
    path("ksiazka/dodaj/", views.dodaj_ksiazke, name = "dodaj_ksiazke"),

    path("o-nas/", views.o_nas, name="o_nas"),
    path("powitanie/<str:imie>/", views.powitanie, name ="powitanie"),
    path("ksiazki/", views.ksiazki, name="ksiazki"),

    path("ksiazka/<int:numer>/edytuj/", views.edytuj_ksiazke, name="edytuj_ksiazke"),
    path("ksiazka/<int:numer>/usun/", views.usun_ksiazke, name="usun_ksiazke"),
    path("autor/dodaj/", views.dodaj_autora, name="dodaj_autora"),
    path("ksiazka/<int:numer>/wypozycz/", views.wypozycz, name="wypozycz"),
    
    path("ksiazka/<int:numer>/zwroc", views.zwroc, name="zwroc"),
    path("czytelnik/<int:numer>/", views.czytelnik, name="czytelnik"),
]