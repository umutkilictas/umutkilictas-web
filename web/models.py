from django.db import models
from django.urls import reverse
from django.utils import timezone

from .markdown_utils import (
    estimate_reading_minutes,
    parse_metrics,
    render_markdown,
    split_technologies,
)


class BilingualMixin:
    """
    Provides `.t('field_name', lang)` lookup with automatic fallback to Turkish
    whenever an English translation field is left blank in Django Admin.
    """

    def t(self, field_base: str, lang: str = 'tr') -> str:
        if lang == 'en':
            en_val = getattr(self, f'{field_base}_en', '') or ''
            if en_val.strip():
                return en_val
        return getattr(self, f'{field_base}_tr', '') or ''


class SiteProfile(BilingualMixin, models.Model):
    """
    Singleton-like editorial profile editable directly from Django Admin.
    Controls the homepage headline, lede paragraph, and about narrative.
    """

    owner_name = models.CharField(max_length=120, default='Umut Kılıçtaş', verbose_name='Ad Soyad')
    role_tr = models.CharField(max_length=160, default='Bilgisayar Mühendisi', verbose_name='Ünvan (TR)')
    role_en = models.CharField(max_length=160, blank=True, default='Computer Engineer', verbose_name='Ünvan (EN)')
    location_tr = models.CharField(max_length=120, default='Ankara, Türkiye', verbose_name='Konum (TR)')
    location_en = models.CharField(max_length=120, blank=True, default='Ankara, Turkey', verbose_name='Konum (EN)')

    headline_tr = models.CharField(max_length=240, verbose_name='Ana Başlık (TR)')
    headline_en = models.CharField(max_length=240, blank=True, verbose_name='Ana Başlık (EN)')
    lede_tr = models.TextField(verbose_name='Giriş Paragrafı (TR)')
    lede_en = models.TextField(blank=True, verbose_name='Giriş Paragrafı (EN)')

    about_body_tr = models.TextField(blank=True, verbose_name='Hakkımda / Yaklaşım (Markdown - TR)')
    about_body_en = models.TextField(blank=True, verbose_name='Hakkımda / Yaklaşım (Markdown - EN)')

    availability_tr = models.CharField(max_length=160, blank=True, verbose_name='Durum Notu (TR)')
    availability_en = models.CharField(max_length=160, blank=True, verbose_name='Durum Notu (EN)')
    show_availability = models.BooleanField(default=True, verbose_name='Durum Notunu Göster')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Son Güncelleme')

    class Meta:
        verbose_name = 'Site Profili'
        verbose_name_plural = 'Site Profili'

    def __str__(self):
        return f"{self.owner_name} — Profil"

    @classmethod
    def get_solo(cls) -> 'SiteProfile':
        obj = cls.objects.first()
        if obj is not None:
            return obj
        return cls(
            owner_name='Umut Kılıçtaş',
            role_tr='Bilgisayar Mühendisi',
            role_en='Computer Engineer',
            location_tr='Ankara, Türkiye',
            location_en='Ankara, Turkey',
            headline_tr='Temiz Python sistemleri, graf sinir ağları ve gömülü yazılımlar.',
            headline_en='Clean Python systems, graph neural networks, and embedded firmware.',
            lede_tr=(
                'Python veri boru hatları, graf sinir ağları (PyTorch Geometric) ve düşük seviyeli '
                'sistemler üzerine çalışan bir bilgisayar mühendisiyim.'
            ),
            lede_en=(
                'Computer engineer working on Python data pipelines, graph neural networks '
                '(PyTorch Geometric), and low-level embedded systems.'
            ),
            availability_tr='Mühendislik rollerine ve teknik iş birliklerine açık',
            availability_en='Open to engineering roles and technical collaborations',
            show_availability=True,
        )


class Project(BilingualMixin, models.Model):
    CATEGORY_CHOICES = [
        ('python-ml', 'Python & ML'),
        ('vision', 'Bilgisayarla Görü'),
        ('web-backend', 'Web & Backend'),
        ('embedded', 'Gömülü Sistemler'),
    ]

    DIAGRAM_CHOICES = [
        ('none', 'Diyagram Yok'),
        ('gnn_bipartite', 'GNN Bipartite Graf (APK ↔ İzin)'),
        ('gnn_benchmark', 'GNN Model Doğruluk Kıyaslaması'),
        ('opencv_pipeline', 'OpenCV Algılama Boru Hattı'),
    ]

    slug = models.SlugField(max_length=200, unique=True, verbose_name='URL Slug')
    year = models.CharField(max_length=20, default='2025', verbose_name='Yıl')
    category = models.CharField(max_length=32, choices=CATEGORY_CHOICES, default='python-ml', verbose_name='Kategori')

    title_tr = models.CharField(max_length=200, verbose_name='Başlık (TR)')
    title_en = models.CharField(max_length=200, blank=True, verbose_name='Başlık (EN)')
    tag_tr = models.CharField(max_length=120, verbose_name='Üst Etiket (TR)')
    tag_en = models.CharField(max_length=120, blank=True, verbose_name='Üst Etiket (EN)')
    summary_tr = models.CharField(max_length=360, verbose_name='Kısa Özet (TR)')
    summary_en = models.CharField(max_length=360, blank=True, verbose_name='Kısa Özet (EN)')
    body_tr = models.TextField(verbose_name='Vaka Analizi (Markdown - TR)')
    body_en = models.TextField(blank=True, verbose_name='Vaka Analizi (Markdown - EN)')

    metrics_tr = models.TextField(
        blank=True,
        verbose_name='Ölçümler / Metrikler (TR)',
        help_text='Her satıra "Etiket | Değer" formatında yazın (Örn: Veri Seti | 11.035 APK)',
    )
    metrics_en = models.TextField(
        blank=True,
        verbose_name='Ölçümler / Metrikler (EN)',
        help_text='One "Label | Value" pair per line.',
    )
    technologies = models.CharField(
        max_length=300,
        blank=True,
        verbose_name='Teknolojiler',
        help_text='Virgülle ayırın; parantez içi virgüller korunur.',
    )

    diagram_type = models.CharField(max_length=32, choices=DIAGRAM_CHOICES, default='none', verbose_name='Yerleşik Teknik Diyagram')
    cover_image = models.ImageField(upload_to='projects/', blank=True, null=True, verbose_name='Proje Görseli (Opsiyonel)')
    github_url = models.URLField(blank=True, verbose_name='GitHub Deposu')
    live_url = models.URLField(blank=True, verbose_name='Canlı Demo URL')

    featured = models.BooleanField(default=False, verbose_name='Ana Sayfada Göster')
    is_published = models.BooleanField(default=True, verbose_name='Yayında')
    display_order = models.PositiveIntegerField(default=0, verbose_name='Sıra')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Proje'
        verbose_name_plural = 'Projeler'
        ordering = ['display_order', '-created_at']

    def __str__(self):
        return self.title_tr

    def get_technologies(self) -> list[str]:
        return split_technologies(self.technologies)

    def get_metrics(self, lang: str = 'tr') -> list[tuple[str, str]]:
        return parse_metrics(self.t('metrics', lang))

    def get_body_html(self, lang: str = 'tr') -> str:
        return render_markdown(self.t('body', lang))

    def get_url(self, lang: str = 'tr') -> str:
        name = 'web:project_detail_en' if lang == 'en' else 'web:project_detail_tr'
        return reverse(name, kwargs={'slug': self.slug})


class Note(BilingualMixin, models.Model):
    CATEGORY_CHOICES = [
        ('python', 'Python'),
        ('gnn', 'GNN & ML'),
        ('opencv', 'OpenCV'),
        ('architecture', 'Mimari & Web'),
    ]

    slug = models.SlugField(max_length=200, unique=True, verbose_name='URL Slug')
    category = models.CharField(max_length=32, choices=CATEGORY_CHOICES, default='python', verbose_name='Kategori')
    title_tr = models.CharField(max_length=220, verbose_name='Başlık (TR)')
    title_en = models.CharField(max_length=220, blank=True, verbose_name='Başlık (EN)')
    summary_tr = models.CharField(max_length=360, verbose_name='Özet (TR)')
    summary_en = models.CharField(max_length=360, blank=True, verbose_name='Özet (EN)')
    body_tr = models.TextField(verbose_name='İçerik (Markdown - TR)')
    body_en = models.TextField(blank=True, verbose_name='İçerik (Markdown - EN)')

    published_at = models.DateField(default=timezone.localdate, verbose_name='Yayın Tarihi')
    is_published = models.BooleanField(default=True, verbose_name='Yayında')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Teknik Not'
        verbose_name_plural = 'Teknik Notlar'
        ordering = ['-published_at', '-created_at']

    def __str__(self):
        return self.title_tr

    def get_body_html(self, lang: str = 'tr') -> str:
        return render_markdown(self.t('body', lang))

    def get_reading_minutes(self, lang: str = 'tr') -> int:
        return estimate_reading_minutes(self.t('body', lang))

    def get_url(self, lang: str = 'tr') -> str:
        name = 'web:note_detail_en' if lang == 'en' else 'web:note_detail_tr'
        return reverse(name, kwargs={'slug': self.slug})


class Experience(BilingualMixin, models.Model):
    role_tr = models.CharField(max_length=200, verbose_name='Pozisyon (TR)')
    role_en = models.CharField(max_length=200, blank=True, verbose_name='Pozisyon (EN)')
    organization_tr = models.CharField(max_length=220, verbose_name='Kurum (TR)')
    organization_en = models.CharField(max_length=220, blank=True, verbose_name='Kurum (EN)')
    location_tr = models.CharField(max_length=100, blank=True, verbose_name='Konum (TR)')
    location_en = models.CharField(max_length=100, blank=True, verbose_name='Konum (EN)')
    period_tr = models.CharField(max_length=100, blank=True, verbose_name='Tarih Aralığı (TR)')
    period_en = models.CharField(max_length=100, blank=True, verbose_name='Tarih Aralığı (EN)')
    description_tr = models.TextField(verbose_name='Sorumluluklar (Satır başı madde - TR)')
    description_en = models.TextField(blank=True, verbose_name='Sorumluluklar (Satır başı madde - EN)')

    start_date = models.DateField(blank=True, null=True, verbose_name='Başlangıç Tarihi')
    end_date = models.DateField(blank=True, null=True, verbose_name='Bitiş Tarihi')
    is_current = models.BooleanField(default=False, verbose_name='Devam Ediyor')
    display_order = models.PositiveIntegerField(default=0, verbose_name='Sıra')

    class Meta:
        verbose_name = 'Deneyim'
        verbose_name_plural = 'Deneyimler'
        ordering = ['display_order', '-start_date']

    def __str__(self):
        return f"{self.role_tr} — {self.organization_tr}"

    def get_bullets(self, lang: str = 'tr') -> list[str]:
        raw = self.t('description', lang)
        return [line.strip().lstrip('-•* ') for line in raw.splitlines() if line.strip()]


class Education(BilingualMixin, models.Model):
    institution_tr = models.CharField(max_length=200, verbose_name='Kurum (TR)')
    institution_en = models.CharField(max_length=200, blank=True, verbose_name='Kurum (EN)')
    faculty_tr = models.CharField(max_length=200, blank=True, verbose_name='Fakülte (TR)')
    faculty_en = models.CharField(max_length=200, blank=True, verbose_name='Fakülte (EN)')
    degree_tr = models.CharField(max_length=200, verbose_name='Derece / Bölüm (TR)')
    degree_en = models.CharField(max_length=200, blank=True, verbose_name='Derece / Bölüm (EN)')
    gpa_label_tr = models.CharField(max_length=80, blank=True, verbose_name='Not / Derece Etiketi (TR)')
    gpa_label_en = models.CharField(max_length=80, blank=True, verbose_name='Not / Derece Etiketi (EN)')
    location = models.CharField(max_length=100, blank=True, verbose_name='Konum')
    period = models.CharField(max_length=80, blank=True, verbose_name='Yıllar')
    display_order = models.PositiveIntegerField(default=0, verbose_name='Sıra')

    class Meta:
        verbose_name = 'Eğitim'
        verbose_name_plural = 'Eğitimler'
        ordering = ['display_order']

    def __str__(self):
        return f"{self.degree_tr} ({self.institution_tr})"


class Certificate(BilingualMixin, models.Model):
    name_tr = models.CharField(max_length=240, verbose_name='Sertifika Adı (TR)')
    name_en = models.CharField(max_length=240, blank=True, verbose_name='Sertifika Adı (EN)')
    issuer = models.CharField(max_length=200, verbose_name='Veren Kurum')
    description_tr = models.TextField(blank=True, verbose_name='Açıklama (TR)')
    description_en = models.TextField(blank=True, verbose_name='Açıklama (EN)')
    issue_date = models.DateField(blank=True, null=True, verbose_name='Veriliş Tarihi')
    certificate_no = models.CharField(max_length=100, blank=True, verbose_name='Belge No')
    credential_url = models.URLField(blank=True, verbose_name='Doğrulama URL')
    certificate_file = models.FileField(upload_to='certificates/', blank=True, null=True, verbose_name='Belge Dosyası (PDF)')
    is_published = models.BooleanField(default=True, verbose_name='Yayında')
    display_order = models.PositiveIntegerField(default=0, verbose_name='Sıra')

    class Meta:
        verbose_name = 'Sertifika'
        verbose_name_plural = 'Sertifikalar'
        ordering = ['display_order', '-issue_date']

    def __str__(self):
        return f"{self.name_tr} — {self.issuer}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=120, verbose_name='Ad Soyad')
    email = models.EmailField(verbose_name='E-posta')
    subject = models.CharField(max_length=200, verbose_name='Konu')
    message = models.TextField(verbose_name='Mesaj')
    lang = models.CharField(max_length=5, default='tr', verbose_name='Dil')
    is_read = models.BooleanField(default=False, verbose_name='Okundu')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Tarih')

    class Meta:
        verbose_name = 'İletişim Mesajı'
        verbose_name_plural = 'İletişim Mesajları'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} — {self.subject}"
