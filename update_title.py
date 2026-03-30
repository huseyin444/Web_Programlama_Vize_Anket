import os
import django
import sys

# Django ortamını ayarla
sys.path.append(r"C:\Users\Husey\Desktop\web_programlama_vize_django_anket\bitmiş hali")
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'FormSitesi.settings')
django.setup()

from anketler.models import Anket

def baslik_duzelt():
    try:
        anket = Anket.objects.get(baslik="Dijital Yaşam ve Gelecek Anketi 2024")
        anket.baslik = "Dijital Yaşam ve Gelecek Anketi"
        anket.save()
        print(f"Başlık başarıyla güncellendi: {anket.baslik}")
    except Anket.DoesNotExist:
        print("Anket bulunamadı veya zaten güncellenmiş.")

if __name__ == "__main__":
    baslik_duzelt()
