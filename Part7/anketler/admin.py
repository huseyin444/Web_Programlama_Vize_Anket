from django.contrib import admin
from .models import Soru, Secenek

class SecenekInline(admin.TabularInline):
    model = Secenek
    extra = 3

class SoruAdmin(admin.ModelAdmin):
    fieldsets = [
        ("Soru Metni", {"fields": ["icerik_metni"]}),
        ("Tarih Bilgisi", {"fields": ["olusma_tarihi"], "classes": ["collapse"]}),
    ]
    inlines = [SecenekInline]
    list_display = ["icerik_metni", "olusma_tarihi", "yeni_mi"]
    list_filter = ["olusma_tarihi"]
    search_fields = ["icerik_metni"]

admin.site.register(Soru, SoruAdmin)
