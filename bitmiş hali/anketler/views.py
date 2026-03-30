from django.db.models import F
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.views import generic
from django.utils import timezone
from django.contrib import messages

from .models import Anket, Soru, Secenek

class AnketListesi(generic.ListView):
    template_name = "anketler/index.html"
    context_object_name = "aktif_anketler"

    def get_queryset(self):
        """Yalnızca yayınlanma tarihi bugün veya geçmişte olanları getirir."""
        return Anket.objects.filter(olusma_tarihi__lte=timezone.now()).order_by("-olusma_tarihi")

class AnketDetayi(generic.DetailView):
    model = Anket
    template_name = "anketler/detay.html"

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        obj.izlenme = F('izlenme') + 1
        obj.save(update_fields=['izlenme'])
        return obj

class AnketSonucu(generic.DetailView):
    model = Anket
    template_name = "anketler/sonuclar.html"
    context_object_name = "anket_verisi"

def oy_kullan(request, anket_id):
    mevcut_anket = get_object_or_404(Anket, pk=anket_id)
    secim_listesi = []
    hatali_secim = False

    # Her soru için gelen seçeneği kontrol et
    for soru in mevcut_anket.anket_sorulari.all():
        secenek_anahtari = f"soru_{soru.id}"
        secenek_pk = request.POST.get(secenek_anahtari)
        
        if not secenek_pk:
            hatali_secim = True
            break
        
        try:
            secilen_obje = soru.soru_secenekleri.get(pk=secenek_pk)
            secim_listesi.append(secilen_obje)
        except (KeyError, Secenek.DoesNotExist):
            hatali_secim = True
            break

    if hatali_secim:
        return render(
            request,
            "anketler/detay.html",
            {
                "anket": mevcut_anket,
                "error_message": "Lütfen her soruya bir cevap veriniz!",
            },
        )
    else:
        # Seçimleri kaydet
        for s in secim_listesi:
            s.oy_miktari = F("oy_miktari") + 1
            s.save()
        
        messages.info(request, "Oyunuz sisteme kaydedildi. Katılım için teşekkürler.")
        return HttpResponseRedirect(reverse("anketler:sonuclar", args=(mevcut_anket.id,)))
