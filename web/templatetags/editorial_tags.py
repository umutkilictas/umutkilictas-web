from django import template
from django.utils.safestring import mark_safe

from web.markdown_utils import render_markdown

register = template.Library()


@register.simple_tag
def tr(obj, field_base: str, lang: str = 'tr') -> str:
    if obj is None:
        return ''
    if hasattr(obj, 't'):
        return obj.t(field_base, lang)
    return getattr(obj, field_base, '') or ''


@register.simple_tag
def render_md(text: str) -> str:
    return mark_safe(render_markdown(text or ''))


@register.simple_tag
def metrics_for(project, lang: str = 'tr'):
    return project.get_metrics(lang)


@register.simple_tag
def bullets_for(experience, lang: str = 'tr'):
    return experience.get_bullets(lang)


@register.simple_tag
def reading_min(note, lang: str = 'tr') -> int:
    return note.get_reading_minutes(lang)


@register.simple_tag
def project_url(project, lang: str = 'tr') -> str:
    return project.get_url(lang)


@register.simple_tag
def note_url(note, lang: str = 'tr') -> str:
    return note.get_url(lang)
