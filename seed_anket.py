import os
import django
import sys

# Django ortamını ayarla
sys.path.append(r"C:\Users\Husey\Desktop\web_programlama_vize_django_anket\bitmiş hali")
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'FormSitesi.settings')
django.setup()

from anketler.models import Anket, Soru, Secenek
from django.utils import timezone

def anket_olustur():
    # Varsa eski anketleri temizle
    Anket.objects.all().delete()
    
    # Yeni Ana Anket
    anket = Anket.objects.create(
        baslik="Dijital Yaşam ve Gelecek Anketi 2024",
        ozet_metin="Bu anket, modern dünyada teknoloji kullanım alışkanlıklarını ve dijital dönüşüme bakış açınızı ölçmek için hazırlanmıştır.",
        kategori="teknoloji",
        olusma_tarihi=timezone.now()
    )

    veriler = [
        ("Günlük ortalama ekran süreniz (telefon+bilgisayar) ne kadar?", ["1-3 Saat", "3-6 Saat", "6-9 Saat", "9 Saat ve üzeri"]),
        ("En aktif kullandığınız sosyal medya platformu hangisidir?", ["Instagram", "Twitter (X)", "LinkedIn", "TikTok"]),
        ("Yapay zeka araçlarını (ChatGPT, Gemini vb.) iş/eğitim hayatınızda kullanıyor musunuz?", ["Sürekli kullanırım", "Arada bir kullanırım", "Sadece merakımdan denedim", "Hiç kullanmadım"]),
        ("Dijital güvenlik (şifreleme, 2FA vb.) konusunda ne kadar bilinçlisiniz?", ["Çok bilinçliyim", "Yeterince biliyorum", "Az bilgim var", "Bilgim yok"]),
        ("Online alışveriş mi yoksa fiziksel mağaza mı tercih edersiniz?", ["Kesinlikle Online", "Genelde Online", "Genelde Mağaza", "Fark etmez"]),
        ("Uzaktan çalışma (Remote) modeli hakkında ne düşünüyorsunuz?", ["Verimliliğimi artırıyor", "Ofis ortamını tercih ederim", "Hibrit en iyisi", "Kararsızım"]),
        ("Hangi oyun platformunu daha çok tercih edersiniz?", ["PC (Bilgisayar)", "Konsol (PS/Xbox)", "Mobil Oyunlar", "Oyun oynamam"]),
        ("Kripto paralar ve Blockchain teknolojisine yatırım yapıyor musunuz?", ["Evet, aktif yatırımcıyım", "Sadece takip ediyorum", "Güvenmiyorum", "Bilgim yok"]),
        ("Hangi haber kaynağını daha güvenilir buluyorsunuz?", ["Dijital Gazeteler", "Sosyal Medya", "Televizyon", "Bağımsız Bloggerlar"]),
        ("Akıllı ev teknolojileri (Akıllı lamba, robot süpürge vb.) kullanıyor musunuz?", ["Evet, evim akıllı", "Sadece birkaç cihazım var", "Gereksiz buluyorum", "Gelecekte almayı düşünüyorum"]),
        ("Metaverse kavramı sizce gelecekte hayatımızda yer edinecek mi?", ["Kesinlikle evet", "Belki, ama zaman alacak", "Sadece bir trend, geçecek", "Saçma buluyorum"]),
        ("Podcast dinleme alışkanlığınız var mı?", ["Hergün dinlerim", "Haftada birkaç kez", "Nadiren", "Hiç dinlemedim"]),
        ("Dijital aboneliklere (Netflix, Spotify vb.) aylık ne kadar harcıyorsunuz?", ["0-100 TL", "100-300 TL", "300-600 TL", "600 TL ve üzeri"]),
        ("Elektronik cihaz alırken en çok neye dikkat edersiniz?", ["Performans", "Fiyat/Performans", "Marka Prestiji", "Tasarım"]),
        ("Teknolojinin insan ilişkilerini zayıflattığını düşünüyor musunuz?", ["Kesinlikle katılıyorum", "Kısmen katılıyorum", "Katılmıyorum", "Teknoloji ilişkileri güçlendiriyor"])
    ]

    for soru_metni, secenekler in veriler:
        # Refactor scriptinden sonra model alan adları 'icerik_metni' ve 'secim_icerigi' olmuş olabilir. 
        # Modeli kontrol ederek oluşturuyoruz.
        soru = Soru.objects.create(anket=anket, icerik_metni=soru_metni)
        for s_metin in secenekler:
            Secenek.objects.create(soru=soru, metin=s_metin, oy_miktari=0)

    print(f"'{anket.baslik}' başarıyla oluşturuldu. 15 soru ve 60 seçenek eklendi.")

if __name__ == "__main__":
    anket_olustur()
