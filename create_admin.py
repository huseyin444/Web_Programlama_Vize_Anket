import os
import django
import sys

# Django ortamını ayarla
sys.path.append(r"C:\Users\Husey\Desktop\web_programlama_vize_django_anket\bitmiş hali")
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'FormSitesi.settings')
django.setup()

from django.contrib.auth.models import User

def admin_olustur():
    username = 'admin'
    password = 'admin123'
    email = 'admin@example.com'

    if not User.objects.filter(username=username).exists():
        User.objects.create_superuser(username, email, password)
        print(f"Yönetici hesabı başarıyla oluşturuldu!")
        print(f"Kullanıcı Adı: {username}")
        print(f"Şifre: {password}")
    else:
        user = User.objects.get(username=username)
        user.set_password(password)
        user.save()
        print(f"'{username}' kullanıcısının şifresi '{password}' olarak güncellendi.")

if __name__ == "__main__":
    admin_olustur()
