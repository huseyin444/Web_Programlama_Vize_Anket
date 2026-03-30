from django.db import models
from django.utils import timezone
import datetime

class Soru(models.Model):
    icerik_metni = models.CharField(max_length=200)
    olusma_tarihi = models.DateTimeField("Oluşturulma Tarihi")

    def __str__(self):
        return self.icerik_metni

    def yeni_mi(self):
        return self.olusma_tarihi >= timezone.now() - datetime.timedelta(days=1)

class Secenek(models.Model):
    soru = models.ForeignKey(Soru, on_delete=models.CASCADE)
    secim_icerigi = models.CharField(max_length=200)
    oy_miktari = models.IntegerField(default=0)

    def __str__(self):
        return self.secim_icerigi
