import os
import django
import sys

# Django ortamını ayarla
sys.path.append(r"C:\Users\Husey\Desktop\web_programlama_vize_django_anket\bitmiş hali")
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'FormSitesi.settings')
django.setup()

from anketler.models import Anket, Soru, Secenek
from django.utils import timezone

def toplu_anket_ekle():
    anketler_verisi = [
        {
            "baslik": "Sürdürülebilirlik ve Çevre Bilinci",
            "ozet": "Doğayı ne kadar koruyoruz? Bu anket ekolojik ayak izinizi ve çevre duyarlılığınızı ölçer.",
            "kat": "genel",
            "sorular": [
                ("Evde çöplerinizi ayrıştırıyor musunuz?", ["Her zaman", "Genellikle", "Nadiren", "Hiçbir zaman"]),
                ("Tek kullanımlık plastik ürünler hakkında ne düşünüyorsunuz?", ["Tamamen yasaklanmalı", "Kullanımı azaltılmalı", "Geri dönüşüm yeterli", "Gerekli buluyorum"]),
                ("Su tasarrufu için hangi önlemi alıyorsunuz?", ["Kısa duş alırım", "Muslukları kontrol ederim", "Gri su kullanırım", "Önlem almıyorum"]),
                ("Elektrikli araçların gelecekte yaygınlaşacağına inanıyor musunuz?", ["Kesinlikle evet", "Kısmen evet", "Zor görünüyor", "Geleceği yok"]),
                ("Giyim alışkanlıklarınızda 'Hızlı Moda' (Fast Fashion) etkisinde misiniz?", ["Çok etkisindeyim", "Orta seviye", "Sadece ihtiyacım olanı alırım", "Sürdürülebilir markaları seçerim"]),
                ("Sıfır Atık projesine destek veriyor musunuz?", ["Aktif destekçiyim", "Sadece takip ediyorum", "Pek ilgilenmiyorum", "Bilgim yok"]),
                ("Küresel ısınmanın önümüzdeki 10 yılda hayatımızı nasıl etkileyeceğini düşünüyorsunuz?", ["Yıkıcı olacak", "Ciddi etkiler yaratacak", "Hafif hissedeceğiz", "Abartıldığını düşünüyorum"]),
                ("Yerel üretim gıdaları tercih ediyor musunuz?", ["Her zaman", "Çoğunlukla", "Nadiren", "Fark etmez"]),
                ("Kağıt kullanımını azaltmak için dijital araçları tercih eder misiniz?", ["Kesinlikle evet", "Çoğunlukla", "Bazen", "Kağıt hissini severim"]),
                ("Doğada çözünmeyen atıklar (pil, yağ vb.) için ne yapıyorsunuz?", ["Atık toplama merkezine götürürüm", "Belediye kutularına atarım", "Normal çöpe atarım", "Evde biriktiririm"]),
                ("Ağaç dikme kampanyalarına katıldınız mı?", ["Evet, düzenli katılırım", "Birkaç kez katıldım", "Katılmak istiyorum", "Hiç katılmadım"]),
                ("Güneş enerjisi panellerini evinizde kullanmak ister misiniz?", ["Çok isterim", "Maddi imkan olursa evet", "Verimli bulmuyorum", "Gereksiz"]),
                ("Toplu taşıma mı yoksa şahsi araç mı çevreci?", ["Toplu taşıma", "Elektrikli araç", "Bisiklet/Yürüyüş", "Şahsi araç rahatlığı"]),
                ("Deniz kirliliği hakkında ne kadar endişelisiniz?", ["Çok endişeliyim", "Endişeliyim", "Hafif endişeliyim", "Endişelenmiyorum"]),
                ("Doğa dostu temizlik ürünleri kullanıyor musunuz?", ["Evet, sadece onları alırım", "Bazen tercih ederim", "Pahalı buluyorum", "İşe yaramadığını düşünüyorum"])
            ]
        },
        {
            "baslik": "Kültür, Sanat ve Sinema Tercihleri",
            "ozet": "Sanatsal zevklerinizi ve kültürel etkinliklere olan ilginizi keşfedin.",
            "kat": "egitim",
            "sorular": [
                ("En sevdiğiniz film türü hangisidir?", ["Bilim Kurgu / Fantastik", "Dram / Romantik", "Korku / Gerilim", "Belgesel"]),
                ("Bir yılda ortalama kaç kez sinemaya gidersiniz?", ["12'den fazla", "6-12 arası", "1-5 arası", "Hiç gitmem"]),
                ("Hangi müzik türü ruh halinizi en iyi yansıtır?", ["Klasik / Caz", "Rock / Metal", "Pop / Elektronik", "Halk Müziği / Arabesk"]),
                ("Müze ve sanat galerilerini ziyaret eder misiniz?", ["Ayda en az bir kez", "Yılda birkaç kez", "Sadece tatillerde", "Hiç ilgimi çekmez"]),
                ("Bir müzik enstrümanı çalıyor musunuz?", ["Evet, profesyonelim", "Hobi olarak çalıyorum", "Öğrenmek istiyorum", "Hayır, çalmıyorum"]),
                ("Tiyatro mu yoksa Sinema mı daha etkileyici?", ["Kesinlikle Tiyatro", "Kesinlikle Sinema", "İkisi de farklı", "İkisi de sıkıcı"]),
                ("Okuduğunuz kitaplarda en çok neye dikkat edersiniz?", ["Yazarın üslubuna", "Konunun derinliğine", "Çok satanlarda olmasına", "Kapak tasarımına"]),
                ("Dijital sanat ve NFT dünyasını takip ediyor musunuz?", ["Evet, yatırım bile yapıyorum", "Sadece takipteyim", "Saçma buluyorum", "Bilgim yok"]),
                ("Klasik edebiyat eserleri hakkında ne düşünüyorsunuz?", ["Herkes okumalı", "Bazen sıkıcı olabiliyor", "Modern eserleri yeğlerim", "Gereksiz buluyorum"]),
                ("Hangi dönemde yaşayıp sanat yapmak isterdiniz?", ["Rönesans", "Antik Yunan", "90'lar Pop Dönemi", "Gelecek Çağı"]),
                ("Yabancı dilde film izlerken tercihinizi hangisinden yana yaparsınız?", ["Altyazılı", "Dublajlı", "Orijinal (Dilsiz)", "İzlemem"]),
                ("Şiir yazma veya okuma alışkanlığınız var mı?", ["Evet, şiir benim hayatım", "Arada bir okurum", "Eskiden vardı", "Hiç ilgilenmem"]),
                ("Geleneksel Türk el sanatlarına (Ebru, Hat vb.) ilginiz var mı?", ["Evet, kursuna gidiyorum", "Beğenerek izliyorum", "Eski buluyorum", "Hiç ilgim yok"]),
                ("Fotoğraf çekmek sizin için ne ifade eder?", ["Bir sanat dalı", "Anı biriktirmek", "Sadece sosyal medya için", "İşim değil"]),
                ("Sokak sanatçıları (Müzisyenler, Duvar ressamları) hakkında ne düşünüyorsunuz?", ["Şehre ruh katıyorlar", "Desteklenmeliler", "Gürültü/Kirlilik yapıyorlar", "Fark etmiyorum"])
            ]
        },
        {
            "baslik": "Ekonomi ve Finansal Okuryazarlık",
            "ozet": "Para yönetimi, yatırım araçları ve tasarruf alışkanlıklarınızı test edin.",
            "kat": "genel",
            "sorular": [
                ("Aylık gelirinizi planlı bir şekilde bütçeliyor musunuz?", ["Evet, kuruşu kuruşuna", "Genel bir planım var", "Pek plan yapmam", "Asla plan yapmam"]),
                ("En güvenli yatırım aracı sizce hangisidir?", ["Altın / Döviz", "Gayrimenkul", "Borsa (Hisse Senedi)", "Kripto Paralar"]),
                ("Kredi kartı borcunuzun ne kadarını her ay ödersiniz?", ["Tamamını", "Asgarisini", "Asgariden biraz fazlasını", "Ödeyemiyorum"]),
                ("Acil durum fonu (6 aylık gider kadar nakit) biriktirdiniz mi?", ["Evet, hazır", "Biriktirmeye başladım", "Biriktirmeyi düşünüyorum", "Gerek duymuyorum"]),
                ("Hisse senedi piyasasını takip ediyor musunuz?", ["Günlük takip ederim", "Sadece haberlerden", "Arada bir bakarım", "Hiç anlamam"]),
                ("İndirim dönemlerinde alışveriş yaparken ne kadar rasyonelsiniz?", ["Sadece ihtiyaçlarımı alırım", "Gereksiz şeyler de alırım", "Kendimi durduramam", "İndirimleri takip etmem"]),
                ("Emeklilik planınız şimdiden hazır mı?", ["Evet, özel emekliliğim var", "Devlet emekliliği yeterli", "Gelecekte düşüneceğim", "Anı yaşıyorum"]),
                ("Kripto paralar hakkında ne düşünüyorsunuz?", ["Geleceğin parası", "Yüksek riskli bir kumar", "Sadece bir balon", "Hala anlamaya çalışıyorum"]),
                ("Döviz kurlarındaki dalgalanma hayatınızı ne kadar etkiliyor?", ["Çok fazla", "Orta seviye", "Hafif", "Etkilemiyor"]),
                ("Finansal okuryazarlık eğitimi aldınız mı veya almayı düşünür müsünüz?", ["Aldım", "Almayı çok istiyorum", "Kendi kendime öğrenirim", "Gerek duymuyorum"]),
                ("Birikim yapmak için nelerden feragat edersiniz?", ["Eğlenceden", "Dışarıda yemekten", "Lüks harcamalardan", "Hiçbir şeyden"]),
                ("Enflasyon karşısında paranızı korumak için ne yapıyorsunuz?", ["Emtia alıyorum", "Hisse senedi/Fon alıyorum", "Hemen harcıyorum", "Hiçbir şey yapmıyorum"]),
                ("Pasif gelir kaynaklarınız (Kira, temettü vb.) var mı?", ["Evet, birden fazla", "Evet, bir tane", "Kurmayı planlıyorum", "Hayır, yok"]),
                ("Markalı ürün mü yoksa fiyat/performans ürünü mü tercih edersiniz?", ["Her zaman Marka", "Çoğunlukla Fiyat/Performans", "En ucuzu hangisiyse", "Kalitesine göre değişir"]),
                ("Zenginlik sizin için ne ifade ediyor?", ["Finansal özgürlük", "Güç ve prestij", "Güvenlik", "Mutluluk"])
            ]
        }
    ]

    for anket_data in anketler_verisi:
        anket = Anket.objects.create(
            baslik=anket_data["baslik"],
            ozet_metin=anket_data["ozet"],
            kategori=anket_data["kat"],
            olusma_tarihi=timezone.now()
        )
        for soru_metni, secenekler in anket_data["sorular"]:
            soru = Soru.objects.create(anket=anket, icerik_metni=soru_metni)
            for s_metin in secenekler:
                Secenek.objects.create(soru=soru, metin=s_metin, oy_miktari=0)
        
        print(f"'{anket.baslik}' başarıyla eklendi.")

if __name__ == "__main__":
    toplu_anket_ekle()
