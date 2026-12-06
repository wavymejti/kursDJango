from django.urls import path
from . import views

app_name = "biblioteka"

urlpatterns = [
    path("", views.strona_glowna, name = "strona_glowna"),
    path("ksiazka/<int:numer>/", views.ksiazka, name = "ksiazka"),
    path("o-nas/", views.o_nas, name="o_nas"),
    path("powitanie/<str:imie>/", views.powitanie, name ="powitanie"),
    path("ksiazki/", views.ksiazki, name="ksiazki"),
]