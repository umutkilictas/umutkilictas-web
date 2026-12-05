# umutkilictas.tr

Kişisel portfolyo, vaka analizleri ve teknik notlar için **Django 5.2 LTS + HTMX + saf Editoryal CSS** ile sıfırdan kurulmuş çift dilli (`TR / EN`) web uygulaması.

## Mimari Özeti

Bir ziyaretçi sayfa açtığında istek sırasıyla şu katmanlardan geçer:

1. **`config/urls.py` → `web/urls.py`**: Gelen URL'yi (`/notlar/` veya `/en/notes/`) ilgili Python fonksiyonuna yönlendirir.
2. **`web/views.py`**: Veritabanından kayıtları alır. İstek tarayıcıdan tam sayfa olarak geldiyse tam şablonu, **HTMX** (`HX-Request: true`) ile geldiyse yalnızca değişen HTML parçasını (`templates/web/partials/`) döndürür.
3. **`web/models.py`**: `SiteProfile`, `Project`, `Note`, `Experience`, `Education`, `Certificate` ve `ContactMessage` tablolarını tanımlar. Tüm içerik alanları Django Admin'den düzenlenir; İngilizce alan boşsa otomatik Türkçe metin gösterilir.
4. **`web/markdown_utils.py`**: Dış paket gerektirmeden XSS korumalı Markdown → HTML dönüşümü yapar ve parantez içi virgülleri bölmeden teknoloji listesini ayrıştırır.
5. **`static/css/` + `static/js/site.js`**: Bootstrap kullanmadan kendi CSS değişkenlerimizle (`tokens.css`, `layout.css`, `components.css`) açık kağıt ve koyu okuma modu sunar.

## Yerel Kurulum (Git Bash)

```bash
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py check
python manage.py migrate
python manage.py createsuperuser
python manage.py test web
python manage.py runserver
```

## GitHub Actions CI/CD ve Cenuta Dağıtımı

[`.github/workflows/deploy.yml`](.github/workflows/deploy.yml) iki aşamadan oluşur:

1. **CI (`ci`)**: `main` dalına açılan PR veya push işlemlerinde `manage.py check`, `makemigrations --check --dry-run` ve `manage.py test web` adımlarını çalıştırır.
2. **CD (`deploy`)**: Testler geçerse `collectstatic` alır, `tmp/restart.txt` dosyasını güncelleyerek Cenuta Passenger WSGI sunucusunu yeniden başlatır ve `.env`, `db.sqlite3`, `media/` gibi canlı dosyalara dokunmadan FTP ile senkronize eder.

### Yeni GitHub Deposunda Gereken Secrets

GitHub deposunda **Settings → Secrets and variables → Actions** altına şu 3 sırrı ekleyin:

- `FTP_SERVER`
- `FTP_USERNAME`
- `FTP_PASSWORD`

> **Canlı Güvenlik Kontrolü:** Cenuta üzerindeki `.env` dosyasında `DEBUG=False` ve güçlü bir `SECRET_KEY` tanımlı olmalıdır. `config/settings.py` içinde `DEBUG` varsayılanı zaten `False` olarak ayarlıdır.
