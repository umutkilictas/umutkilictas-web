"""
Lightweight bilingual (TR / EN) UI copy and URL path mapping.

URL-prefix routing ('/' for Turkish, '/en/' for English) keeps links
shareable and SEO-friendly without requiring gettext compilation on Cenuta.
"""

from __future__ import annotations

SUPPORTED_LANGS = ('tr', 'en')
DEFAULT_LANG = 'tr'


UI_STRINGS: dict[str, dict[str, str]] = {
    'tr': {
        'html_lang': 'tr',
        'site_tagline': 'Bilgisayar Mühendisi',
        'nav_work': 'Çalışmalar',
        'nav_notes': 'Notlar',
        'nav_experience': 'Deneyim',
        'nav_certificates': 'Sertifikalar',
        'nav_contact': 'İletişim',
        'nav_menu_label': 'Menü',
        'theme_to_dark': 'Koyu okuma modu',
        'theme_to_light': 'Açık kağıt modu',
        'lang_switch_label': 'EN',
        'lang_switch_title': 'Switch to English',

        'home_title_suffix': 'Bilgisayar Mühendisi & Python Geliştirici',
        'home_meta_desc': 'Umut Kılıçtaş — Python sistemleri, graf sinir ağları (GNN), bilgisayarla görü ve gömülü yazılımlar üzerine mühendislik portfolyosu ve teknik notlar.',
        'home_work_kicker': 'Seçilmiş Çalışmalar',
        'home_all_projects': 'Tüm projeler →',
        'home_notes_kicker': 'Teknik Notlar',
        'home_all_notes': 'Tüm notlar →',
        'home_exp_kicker': 'Deneyim & Eğitim',
        'home_all_exp': 'Özgeçmiş ve eğitim →',
        'home_contact_kicker': 'İletişim',
        'home_contact_heading': 'Teknik notlar, açık kaynak ya da yeni roller üzerine konuşalım.',
        'home_contact_cta': 'İletişim sayfasına git →',
        'read_case_study': 'Vaka analizini oku →',
        'read_note': 'Oku',
        'min_read': 'dk okuma',

        'projects_title': 'Çalışmalar',
        'projects_intro': 'Ölçülebilir veri, temiz mimari ve sahadaki kısıtlar gözetilerek geliştirdiğim yazılım ve araştırma çalışmaları.',
        'filter_all': 'Tümü',
        'projects_empty': 'Bu kategoride henüz yayınlanmış bir çalışma yok.',
        'back_to_projects': '← Tüm çalışmalara dön',
        'tech_heading': 'Kullanılan Araçlar & Kütüphaneler',
        'repo_link': 'GitHub Deposu ↗',
        'demo_link': 'Canlı Önizleme ↗',
        'case_study_label': 'Vaka Analizi',

        'notes_title': 'Teknik Notlar',
        'notes_intro': 'Python, graf sinir ağları, OpenCV ve web mimarisi üzerine çalışırken aldığım kısa teknik notlar.',
        'notes_empty': 'Bu kategoride henüz yayınlanmış bir not yok.',
        'back_to_notes': '← Tüm notlara dön',
        'published_on': 'Yayın tarihi',

        'experience_title': 'Deneyim & Hakkımda',
        'about_heading': 'Yaklaşım',
        'exp_section': 'İş & Staj Deneyimi',
        'edu_section': 'Eğitim',
        'current_badge': 'Devam ediyor',

        'certificates_title': 'Sertifikalar',
        'certificates_intro': 'Bilgisayarla görü, güvenli yazılım geliştirme ve programlama alanlarında tamamladığım teknik eğitim belgeleri.',
        'cert_no_label': 'Belge No',
        'cert_view_pdf': 'Belgeyi Aç (PDF) ↗',
        'cert_verify': 'Doğrula ↗',

        'contact_title': 'İletişim',
        'contact_intro': 'Projeler, teknik tartışmalar veya iş/staj fırsatları için doğrudan e-posta gönderebilir ya da aşağıdaki formu kullanabilirsiniz.',
        'direct_channels': 'Doğrudan Kanallar',
        'copy_email': 'Adresi Kopyala',
        'copied_email': 'Kopyalandı',
        'send_message_title': 'Mesaj Bırakın',
        'form_name': 'Ad Soyad',
        'form_email': 'E-posta Adresi',
        'form_subject': 'Konu',
        'form_message': 'Mesajınız',
        'form_name_ph': 'Adınız ve soyadınız',
        'form_email_ph': 'ornek@eposta.com',
        'form_subject_ph': 'Kısa konu başlığı',
        'form_message_ph': 'Mesajınızı buraya yazabilirsiniz...',
        'form_submit': 'Mesajı Gönder',
        'form_success': 'Mesajınız kaydedildi ve iletildi. En kısa sürede dönüş yapacağım.',
        'form_error': 'Lütfen formdaki eksik veya hatalı alanları kontrol edin.',

        'footer_built': 'Python, Django ve HTMX ile geliştirildi.',
        'err_404_title': 'Sayfa bulunamadı',
        'err_404_body': 'Aradığınız adres taşınmış, silinmiş ya da hiç var olmamış olabilir.',
        'err_404_home': 'Ana sayfaya dön →',
    },
    'en': {
        'html_lang': 'en',
        'site_tagline': 'Computer Engineer',
        'nav_work': 'Work',
        'nav_notes': 'Notes',
        'nav_experience': 'Experience',
        'nav_certificates': 'Certificates',
        'nav_contact': 'Contact',
        'nav_menu_label': 'Menu',
        'theme_to_dark': 'Dark reading mode',
        'theme_to_light': 'Light paper mode',
        'lang_switch_label': 'TR',
        'lang_switch_title': 'Türkçeye geç',

        'home_title_suffix': 'Computer Engineer & Python Developer',
        'home_meta_desc': 'Umut Kılıçtaş — Engineering portfolio and technical notes on Python systems, graph neural networks (GNN), computer vision, and embedded firmware.',
        'home_work_kicker': 'Selected Work',
        'home_all_projects': 'All projects →',
        'home_notes_kicker': 'Technical Notes',
        'home_all_notes': 'All notes →',
        'home_exp_kicker': 'Experience & Education',
        'home_all_exp': 'Full experience & education →',
        'home_contact_kicker': 'Contact',
        'home_contact_heading': 'Let’s talk about Python systems, research, or engineering roles.',
        'home_contact_cta': 'Open contact page →',
        'read_case_study': 'Read case study →',
        'read_note': 'Read',
        'min_read': 'min read',

        'projects_title': 'Work',
        'projects_intro': 'Software and research projects built around measurable results, clear architecture, and real-world constraints.',
        'filter_all': 'All',
        'projects_empty': 'No published projects in this category yet.',
        'back_to_projects': '← Back to all work',
        'tech_heading': 'Tools & Libraries',
        'repo_link': 'GitHub Repository ↗',
        'demo_link': 'Live Demo ↗',
        'case_study_label': 'Case Study',

        'notes_title': 'Technical Notes',
        'notes_intro': 'Field notes written while building with Python, graph neural networks, OpenCV, and server-rendered web architecture.',
        'notes_empty': 'No published notes in this category yet.',
        'back_to_notes': '← Back to all notes',
        'published_on': 'Published',

        'experience_title': 'Experience & About',
        'about_heading': 'Approach',
        'exp_section': 'Work & Internships',
        'edu_section': 'Education',
        'current_badge': 'Current',

        'certificates_title': 'Certificates',
        'certificates_intro': 'Verified coursework and technical certifications in computer vision, secure software development, and programming.',
        'cert_no_label': 'Certificate ID',
        'cert_view_pdf': 'Open PDF ↗',
        'cert_verify': 'Verify ↗',

        'contact_title': 'Contact',
        'contact_intro': 'Reach out directly via email or use the form below for engineering roles, code reviews, or technical discussions.',
        'direct_channels': 'Direct Channels',
        'copy_email': 'Copy Address',
        'copied_email': 'Copied',
        'send_message_title': 'Send a Message',
        'form_name': 'Full Name',
        'form_email': 'Email Address',
        'form_subject': 'Subject',
        'form_message': 'Message',
        'form_name_ph': 'Your full name',
        'form_email_ph': 'you@example.com',
        'form_subject_ph': 'Short subject line',
        'form_message_ph': 'Write your message here...',
        'form_submit': 'Send Message',
        'form_success': 'Your message has been saved and delivered. I will reply shortly.',
        'form_error': 'Please review the highlighted fields before submitting.',

        'footer_built': 'Built with Python, Django, and HTMX.',
        'err_404_title': 'Page not found',
        'err_404_body': 'The requested URL may have moved, been removed, or never existed.',
        'err_404_home': 'Back to home →',
    },
}


def get_ui(lang: str) -> dict[str, str]:
    """Return UI dictionary for 'tr' or 'en', defaulting safely to 'tr'."""
    return UI_STRINGS.get(lang, UI_STRINGS[DEFAULT_LANG])


_TR_TO_EN_EXACT = {
    '/': '/en/',
    '/projeler/': '/en/projects/',
    '/notlar/': '/en/notes/',
    '/deneyim/': '/en/experience/',
    '/sertifikalar/': '/en/certificates/',
    '/iletisim/': '/en/contact/',
}
_EN_TO_TR_EXACT = {v: k for k, v in _TR_TO_EN_EXACT.items()}


def build_lang_switch_url(path: str, target_lang: str) -> str:
    """
    Map the current route path cleanly between Turkish ('/') and English ('/en/').
    Preserves detail slugs for projects and notes.
    """
    normalized = path if path.endswith('/') else f'{path}/'

    if target_lang == 'en':
        if normalized.startswith('/en/'):
            return normalized
        if normalized in _TR_TO_EN_EXACT:
            return _TR_TO_EN_EXACT[normalized]
        if normalized.startswith('/projeler/'):
            return '/en/projects/' + normalized[len('/projeler/'):]
        if normalized.startswith('/notlar/'):
            return '/en/notes/' + normalized[len('/notlar/'):]
        return '/en/'

    if not normalized.startswith('/en/'):
        return normalized
    if normalized in _EN_TO_TR_EXACT:
        return _EN_TO_TR_EXACT[normalized]
    if normalized.startswith('/en/projects/'):
        return '/projeler/' + normalized[len('/en/projects/'):]
    if normalized.startswith('/en/notes/'):
        return '/notlar/' + normalized[len('/en/notes/'):]
    return '/'
