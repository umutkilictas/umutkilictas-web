import logging

from django.conf import settings
from django.contrib import messages
from django.core.mail import EmailMessage
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .forms import ContactForm
from .i18n import build_lang_switch_url, get_ui
from .models import Certificate, Education, Experience, Note, Project, SiteProfile

logger = logging.getLogger(__name__)


def _is_htmx(request) -> bool:
    return request.headers.get('HX-Request') == 'true'


def _base_context(request, lang: str, active_nav: str) -> dict:
    alt_lang = 'en' if lang == 'tr' else 'tr'
    return {
        'lang': lang,
        'alt_lang': alt_lang,
        'lang_switch_url': build_lang_switch_url(request.path, alt_lang),
        'ui': get_ui(lang),
        'active_nav': active_nav,
        'is_htmx': _is_htmx(request),
    }


def _category_label(choices: list[tuple[str, str]], key: str, lang: str) -> str:
    en_overrides = {
        'python-ml': 'Python & ML',
        'vision': 'Computer Vision',
        'web-backend': 'Web & Backend',
        'embedded': 'Embedded Systems',
        'python': 'Python',
        'gnn': 'GNN & ML',
        'opencv': 'OpenCV',
        'architecture': 'Architecture & Web',
    }
    if lang == 'en' and key in en_overrides:
        return en_overrides[key]
    return dict(choices).get(key, key)


def home_view(request, lang: str = 'tr'):
    ctx = _base_context(request, lang, 'home')
    profile = SiteProfile.get_solo()
    featured_projects = list(Project.objects.filter(is_published=True, featured=True)[:3])
    recent_notes = list(Note.objects.filter(is_published=True)[:4])
    experiences = list(Experience.objects.all()[:2])

    ctx.update({
        'profile': profile,
        'lead_project': featured_projects[0] if featured_projects else None,
        'secondary_projects': featured_projects[1:],
        'recent_notes': recent_notes,
        'experiences': experiences,
    })
    return render(request, 'web/home.html', ctx)


def project_list_view(request, lang: str = 'tr'):
    ctx = _base_context(request, lang, 'work')
    selected_cat = request.GET.get('cat', '').strip()
    qs = Project.objects.filter(is_published=True)
    if selected_cat:
        qs = qs.filter(category=selected_cat)

    categories = [
        (key, _category_label(Project.CATEGORY_CHOICES, key, lang))
        for key, _ in Project.CATEGORY_CHOICES
        if Project.objects.filter(is_published=True, category=key).exists()
    ]

    ctx.update({
        'projects': qs,
        'selected_cat': selected_cat,
        'categories': categories,
    })
    if ctx['is_htmx']:
        return render(request, 'web/partials/_project_list.html', ctx)
    return render(request, 'web/projects.html', ctx)


def project_detail_view(request, slug: str, lang: str = 'tr'):
    ctx = _base_context(request, lang, 'work')
    project = get_object_or_404(Project, slug=slug, is_published=True)
    ctx['project'] = project
    return render(request, 'web/project_detail.html', ctx)


def note_list_view(request, lang: str = 'tr'):
    ctx = _base_context(request, lang, 'notes')
    selected_cat = request.GET.get('cat', '').strip()
    qs = Note.objects.filter(is_published=True)
    if selected_cat:
        qs = qs.filter(category=selected_cat)

    categories = [
        (key, _category_label(Note.CATEGORY_CHOICES, key, lang))
        for key, _ in Note.CATEGORY_CHOICES
        if Note.objects.filter(is_published=True, category=key).exists()
    ]

    ctx.update({
        'notes': qs,
        'selected_cat': selected_cat,
        'categories': categories,
    })
    if ctx['is_htmx']:
        return render(request, 'web/partials/_note_list.html', ctx)
    return render(request, 'web/notes.html', ctx)


def note_detail_view(request, slug: str, lang: str = 'tr'):
    ctx = _base_context(request, lang, 'notes')
    note = get_object_or_404(Note, slug=slug, is_published=True)
    ctx['note'] = note
    ctx['note_category_label'] = _category_label(Note.CATEGORY_CHOICES, note.category, lang)
    return render(request, 'web/note_detail.html', ctx)


def experience_view(request, lang: str = 'tr'):
    ctx = _base_context(request, lang, 'experience')
    ctx.update({
        'profile': SiteProfile.get_solo(),
        'experiences': Experience.objects.all(),
        'educations': Education.objects.all(),
    })
    return render(request, 'web/experience.html', ctx)


def certificates_view(request, lang: str = 'tr'):
    ctx = _base_context(request, lang, 'certificates')
    ctx['certificates'] = Certificate.objects.filter(is_published=True)
    return render(request, 'web/certificates.html', ctx)


def _send_contact_notification(contact_msg) -> None:
    recipient_email = (
        getattr(settings, 'CONTACT_NOTIFY_EMAIL', None)
        or getattr(settings, 'PORTFOLIO_EMAIL', 'iletisim@umutkilictas.tr')
    )
    if not recipient_email:
        return
    try:
        email_body = (
            f"umutkilictas.tr İletişim Formundan Yeni Mesaj ({contact_msg.lang.upper()})\n"
            f"{'-' * 48}\n"
            f"Gönderen : {contact_msg.name}\n"
            f"E-posta  : {contact_msg.email}\n"
            f"Konu     : {contact_msg.subject}\n"
            f"{'-' * 48}\n\n"
            f"{contact_msg.message}\n"
        )
        email = EmailMessage(
            subject=f"[umutkilictas.tr] {contact_msg.subject}",
            body=email_body,
            from_email=getattr(settings, 'DEFAULT_FROM_EMAIL', recipient_email),
            to=[recipient_email],
            reply_to=[contact_msg.email],
        )
        email.send(fail_silently=False)
    except Exception:
        logger.exception('Contact form email delivery failed')


def contact_view(request, lang: str = 'tr'):
    ctx = _base_context(request, lang, 'contact')
    ui = ctx['ui']
    submitted_success = False

    if request.method == 'POST':
        form = ContactForm(request.POST, lang=lang)
        if form.is_valid():
            if form.cleaned_data.get('hp_url'):
                submitted_success = True
            else:
                contact_msg = form.save(commit=False)
                contact_msg.lang = lang
                contact_msg.save()
                _send_contact_notification(contact_msg)
                submitted_success = True

            if ctx['is_htmx']:
                ctx.update({
                    'form': ContactForm(lang=lang),
                    'form_success': ui['form_success'],
                })
                return render(request, 'web/partials/_contact_form.html', ctx)

            messages.success(request, ui['form_success'])
            target_name = 'web:contact_en' if lang == 'en' else 'web:contact_tr'
            return redirect(target_name)
    else:
        form = ContactForm(lang=lang)

    ctx['form'] = form
    if submitted_success:
        ctx['form_success'] = ui['form_success']

    if ctx['is_htmx']:
        return render(request, 'web/partials/_contact_form.html', ctx)
    return render(request, 'web/contact.html', ctx)


def sitemap_xml_view(request):
    """Dynamic XML sitemap covering TR and EN routes, projects, and notes."""
    base = 'https://umutkilictas.tr'
    static_routes = [
        '/', '/en/',
        '/projeler/', '/en/projects/',
        '/notlar/', '/en/notes/',
        '/deneyim/', '/en/experience/',
        '/sertifikalar/', '/en/certificates/',
        '/iletisim/', '/en/contact/',
    ]
    urls = [f'{base}{path}' for path in static_routes]

    for proj in Project.objects.filter(is_published=True):
        urls.append(f"{base}{reverse('web:project_detail_tr', kwargs={'slug': proj.slug})}")
        urls.append(f"{base}{reverse('web:project_detail_en', kwargs={'slug': proj.slug})}")

    for note in Note.objects.filter(is_published=True):
        urls.append(f"{base}{reverse('web:note_detail_tr', kwargs={'slug': note.slug})}")
        urls.append(f"{base}{reverse('web:note_detail_en', kwargs={'slug': note.slug})}")

    items = '\n'.join(f'  <url><loc>{u}</loc></url>' for u in urls)
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f'{items}\n'
        '</urlset>\n'
    )
    return HttpResponse(xml, content_type='application/xml')


def custom_404_view(request, exception=None):
    lang = 'en' if request.path.startswith('/en/') else 'tr'
    ctx = _base_context(request, lang, '')
    return render(request, 'web/404.html', ctx, status=404)
