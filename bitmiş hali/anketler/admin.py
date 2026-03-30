from django.contrib import admin
from .models import Anket, Soru, Secenek

class SecenekInline(admin.TabularInline):
    model = Secenek
    extra = 1

class SoruInline(admin.StackedInline):
    model = Soru
    extra = 1
    show_change_link = True

@admin.register(Anket)
class AnketAdmin(admin.ModelAdmin):
    fieldsets = [
        ("Anket Bilgileri", {"fields": ["baslik", "aciklama"]}),
        ("Tarih Bilgileri", {"fields": ["olusma_tarihi"], "classes": ["collapse"]}),
    ]
    inlines = [SoruInline]
    list_display = ["baslik", "olusma_tarihi", "yeni_mi"]
    list_filter = ["olusma_tarihi"]
    search_fields = ["baslik"]

@admin.register(Soru)
class SoruAdmin(admin.ModelAdmin):
    list_display = ["icerik_metni", "anket"]
    inlines = [SecenekInline]
    search_fields = ["icerik_metni"]

admin.site.register(Secenek)
