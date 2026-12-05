from django.conf import settings
from django.db.utils import OperationalError, ProgrammingError

from .models import SiteProfile


def site_context(request):
    """
    Inject global owner metadata and active SiteProfile into every template.
    Handles pre-migration database states gracefully.
    """
    try:
        profile = SiteProfile.get_solo()
    except (OperationalError, ProgrammingError):
        profile = None

    return {
        'SITE_OWNER': getattr(settings, 'PORTFOLIO_OWNER', 'Umut Kılıçtaş'),
        'GITHUB_URL': getattr(settings, 'PORTFOLIO_GITHUB_URL', 'https://github.com/umutkilictas'),
        'LINKEDIN_URL': getattr(settings, 'PORTFOLIO_LINKEDIN_URL', 'https://linkedin.com/in/umut-kilictas'),
        'CONTACT_EMAIL': getattr(settings, 'PORTFOLIO_EMAIL', 'iletisim@umutkilictas.tr'),
        'SITE_PROFILE': profile,
    }
