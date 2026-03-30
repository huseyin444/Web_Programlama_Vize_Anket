from django.urls import path
from . import views

app_name = "anketler"

urlpatterns = [
    path("", views.AnketListesi.as_view(), name="index"),
    path("<int:pk>/detay/", views.AnketDetayi.as_view(), name="detay"),
    path("<int:pk>/sonuclar/", views.AnketSonucu.as_view(), name="sonuclar"),
    path("<int:anket_id>/oylama/", views.oy_kullan, name="oy_kullan"),
]
