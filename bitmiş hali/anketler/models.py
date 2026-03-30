import datetime
from django.db import models
from django.utils import timezone
from django.contrib import admin

class Anket(models.Model):
    KATEGORI_SECENEKLERI = [
        ('genel', 'Genel'),
        ('egitim', 'Eğitim'),
        ('teknoloji', 'Teknoloji'),
        ('spor', 'Spor'),
    ]
    
    baslik = models.CharField("Anket Konusu", max_length=250)
    ozet_metin = models.TextField("Kısa Özet", blank=True, null=True)
    kategori = models.CharField("Kategori", max_length=20, choices=KATEGORI_SECENEKLERI, default='genel')
    olusma_tarihi = models.DateTimeField("Oluşturulma Tarihi", default=timezone.now)
    izlenme = models.PositiveIntegerField("Görüntülenme Sayısı", default=0)

    def __str__(self):
        return self.baslik

    @admin.display(boolean=True, ordering="olusma_tarihi", description="Yeni İçerik mi?")
    def yeni_mi(self):
        simdi = timezone.now()
        return simdi - datetime.timedelta(days=1) <= self.olusma_tarihi <= simdi

class Soru(models.Model):
    anket = models.ForeignKey(Anket, on_delete=models.CASCADE, related_name="anket_sorulari")
    icerik_metni = models.CharField(max_length=300)

    def __str__(self):
        return self.icerik_metni

class Secenek(models.Model):
    soru = models.ForeignKey(Soru, on_delete=models.CASCADE, related_name="soru_secenekleri")
    metin = models.CharField(max_length=200)
    oy_miktari = models.IntegerField(default=0)

    def __str__(self):
        return self.metin
