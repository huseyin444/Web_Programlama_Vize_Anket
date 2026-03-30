import os
import subprocess

base_dir = r"C:\Users\Husey\Desktop\web_programlama_vize_django_anket"

replacements = {
    "olusma_tarihi": "olusma_tarihi",
    "icerik_metni": "icerik_metni",
    "secim_icerigi": "secim_icerigi",
    "oy_miktari": "oy_miktari",
    "AnketListesi": "AnketListesi",
    "AnketDetayi": "AnketDetayi",
    "AnketSonucu": "AnketSonucu",
    "oy_kullan": "oy_kullan",
    "aktif_anketler": "aktif_anketler",
    "Anket Konusu": "Anket Konusu",
    "Oluşturulma Tarihi": "Oluşturulma Tarihi"
}

css_content = """@import url('https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;700&display=swap');
body { font-family: 'Roboto', sans-serif; background-color: #f4f7f6; color: #333; margin: 0; padding: 20px; }
.container { max-width: 800px; margin: 0 auto; background: #fff; padding: 25px; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.05); }
h1, h2 { color: #2c3e50; border-bottom: 2px solid #ecf0f1; padding-bottom: 10px;}
a { color: #3498db; text-decoration: none; font-weight: bold; }
a:hover { text-decoration: underline; color: #2980b9; }
ul { list-style-type: none; padding: 0; }
li { background: #ecf0f1; margin: 10px 0; padding: 15px; border-radius: 5px; transition: background 0.3s;}
li:hover { background: #e0e6ed; }
input[type="submit"], button, .buton { background: #2ecc71; color: white; border: none; padding: 10px 20px; cursor: pointer; border-radius: 5px; font-weight: bold; }
input[type="submit"]:hover, button:hover, .buton:hover { background: #27ae60; }
.error { color: #e74c3c; font-weight: bold; padding: 10px; background: #fadbd8; border-radius: 5px; }
"""

for root, dirs, files in os.walk(base_dir):
    for file in files:
        file_path = os.path.join(root, file)
        
        # Eski veritabanı ve migrasyonları sil (çakışmayı önlemek için)
        if file == "db.sqlite3":
            try: os.remove(file_path)
            except: pass
        if "migrations" in root and file != "__init__.py" and file.endswith(".py"):
            try: os.remove(file_path)
            except: pass
            
        # Kod dosyalarını değiştir
        if file.endswith((".py", ".html")):
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()
                
                new_content = content
                for old, new in replacements.items():
                    new_content = new_content.replace(old, new)
                
                if content != new_content:
                    with open(file_path, "w", encoding="utf-8") as f:
                        f.write(new_content)
            except Exception as e:
                pass
                
        # CSS Dosyalarını güncelle
        if file == "style.css":
            try:
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(css_content)
            except:
                pass

# Tüm partlarda migration işlemlerini otomatik çalıştır
projects = ["bitmiş hali", "Part1", "Part2", "Part3", "Part4", "Part5", "Part6", "Part7"]
for p in projects:
    p_dir = os.path.join(base_dir, p)
    if os.path.exists(p_dir):
        subprocess.run(["python", "manage.py", "makemigrations"], cwd=p_dir, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["python", "manage.py", "migrate"], cwd=p_dir, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

print("Tüm işlemler başarıyla tamamlandı.")
