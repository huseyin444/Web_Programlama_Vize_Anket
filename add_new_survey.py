import os
import django
import sys

# Django ortamını ayarla
sys.path.append(r"C:\Users\Husey\Desktop\web_programlama_vize_django_anket\bitmiş hali")
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'FormSitesi.settings')
django.setup()

from anketler.models import Anket, Soru, Secenek
from django.utils import timezone

def yeni_anket_ekle():
    # Yeni Ana Anket
    anket = Anket.objects.create(
        baslik="Kişisel Gelişim ve Yaşam Kalitesi Analizi",
        ozet_metin="Bu anket, günlük alışkanlıklarınızın ve kişisel gelişim süreçlerinizin yaşam kaliteniz üzerindeki etkisini ölçmeyi amaçlar.",
        kategori="genel",
        olusma_tarihi=timezone.now()
    )

    veriler = [
        ("Güne genelde saat kaçta başlıyorsunuz?", ["05:00 - 07:00", "07:00 - 09:00", "09:00 - 11:00", "Öğleden sonra"]),
        ("Haftalık kitap okuma rutininiz nasıldır?", ["Her gün okurum", "Haftada 2-3 gün", "Ayda bir kitap", "Kitap okumaya vaktim yok"]),
        ("En büyük motivasyon kaynağınız hangisidir?", ["Başarı ve kariyer", "Aile ve sevdiklerim", "Maddi kazanç", "İç huzur ve sağlık"]),
        ("Günde ortalama kaç saat uyuyorsunuz?", ["5 saatten az", "6-7 saat", "8-9 saat", "10 saat ve üzeri"]),
        ("Yeni bir dil öğrenmeye olan ilginiz ne düzeyde?", ["Aktif olarak öğreniyorum", "Çok istiyorum ama başlayamadım", "Sadece temel seviye yeterli", "Gerekli bulmuyorum"]),
        ("Stresli anlarda en çok ne yaparak rahatlarsınız?", ["Egzersiz/Yürüyüş", "Müzik dinlemek", "Uyumak", "Arkadaşlarla vakit geçirmek"]),
        ("Haftada kaç gün spor yapıyorsunuz?", ["Hergün", "2-4 gün", "Nadiren", "Hiç yapmıyorum"]),
        ("Beslenme alışkanlıklarınızda en çok neye dikkat edersiniz?", ["Kalori takibi", "Doğal/Organik olması", "Fast-food'dan kaçınmak", "Hiç dikkat etmiyorum"]),
        ("Yıllık kişisel gelişim bütçeniz (kurs, kitap, eğitim vb.) ne kadar?", ["0-500 TL", "500-2000 TL", "2000-5000 TL", "5000 TL ve üzeri"]),
        ("Hayallerinizi gerçekleştirmek için plan yapar mısınız?", ["Günlük/Haftalık yazarım", "Sadece kafamda planlarım", "Akışına bırakırım", "Plan yapmaya inanmam"]),
        ("Topluluk önünde konuşma yaparken ne hissedersiniz?", ["Kendimden eminim", "Hafif heyecanlıyım", "Çok stres olurum", "Asla yapamam"]),
        ("Dijital detoks (teknolojiden uzak kalma) yapıyor musunuz?", ["Haftada bir tam gün", "Günde birkaç saat", "Yılda bir kez", "Asla yapmam"]),
        ("Zaman yönetimi konusunda kendinizi nasıl görüyorsunuz?", ["Çok planlıyım", "Genelde yetişirim", "Sık sık gecikirim", "Zamanı hiç yönetemem"]),
        ("Sosyal sorumluluk projelerinde yer alır mısınız?", ["Düzenli gönüllüyüm", "Nadiren katılırım", "Sadece bağış yaparım", "Hiç ilgilenmiyorum"]),
        ("Gelecek 5 yıl için kendinizi nerede görüyorsunuz?", ["Kendi işimin sahibi", "Üst düzey yönetici", "Dünyayı gezen bir gezgin", "Aynı konumda/Stabil"])
    ]

    for soru_metni, secenekler in veriler:
        soru = Soru.objects.create(anket=anket, icerik_metni=soru_metni)
        for s_metin in secenekler:
            Secenek.objects.create(soru=soru, metin=s_metin, oy_miktari=0)

    print(f"'{anket.baslik}' başarıyla eklendi. 15 yeni soru ve 60 seçenek veritabanına işlendi.")

if __name__ == "__main__":
    yeni_anket_ekle()
