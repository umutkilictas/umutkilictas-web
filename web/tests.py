from datetime import date

from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse

from web.i18n import build_lang_switch_url
from web.markdown_utils import parse_metrics, render_markdown, split_technologies
from web.models import Certificate, ContactMessage, Education, Experience, Note, Project, SiteProfile


class MarkdownAndHelperTests(TestCase):
    def test_split_technologies_preserves_parentheses(self):
        raw = 'Python, PyTorch Geometric (GCN, GraphSAGE, GAT, GIN), NetworkX'
        self.assertEqual(
            split_technologies(raw),
            ['Python', 'PyTorch Geometric (GCN, GraphSAGE, GAT, GIN)', 'NetworkX'],
        )

    def test_parse_metrics_skips_malformed_lines(self):
        raw = 'Dataset | 11,035 APKs\ninvalid line\nBest | GraphSAGE'
        self.assertEqual(
            parse_metrics(raw),
            [('Dataset', '11,035 APKs'), ('Best', 'GraphSAGE')],
        )

    def test_render_markdown_formatting_and_xss_safety(self):
        md = (
            '## Başlık\n\n'
            'Metin **kalın** ve `kod` içerir.\n\n'
            '- Madde 1\n'
            '- [Güvenli](https://umutkilictas.tr)\n'
            '- [Kötü](javascript:alert(1))\n\n'
            '<script>alert("xss")</script>'
        )
        html_out = render_markdown(md)
        self.assertIn('<h2>Başlık</h2>', html_out)
        self.assertIn('<strong>kalın</strong>', html_out)
        self.assertIn('<code>kod</code>', html_out)
        self.assertIn('href="https://umutkilictas.tr"', html_out)
        self.assertNotIn('javascript:alert', html_out)
        self.assertNotIn('<script>', html_out)
        self.assertIn('&lt;script&gt;', html_out)

    def test_lang_switch_url_mapping(self):
        self.assertEqual(build_lang_switch_url('/', 'en'), '/en/')
        self.assertEqual(build_lang_switch_url('/en/', 'tr'), '/')
        self.assertEqual(build_lang_switch_url('/projeler/gnn/', 'en'), '/en/projects/gnn/')
        self.assertEqual(build_lang_switch_url('/en/notes/test/', 'tr'), '/notlar/test/')


class EditorialSiteTests(TestCase):
    def setUp(self):
        self.pub_project = Project.objects.create(
            slug='test-gnn-project',
            year='2025',
            category='python-ml',
            title_tr='Test GNN Projesi',
            title_en='',
            tag_tr='Python · Test',
            tag_en='Python · Test',
            summary_tr='Kısa Türkçe özet.',
            summary_en='Short English summary.',
            body_tr='## Detay\n\nTürkçe içerik.',
            body_en='',
            technologies='Python, PyTorch Geometric (GCN, GAT)',
            diagram_type='gnn_bipartite',
            featured=True,
            is_published=True,
            display_order=0,
        )
        self.draft_project = Project.objects.create(
            slug='secret-draft-project',
            year='2026',
            category='python-ml',
            title_tr='Taslak Gizli Proje',
            tag_tr='Taslak',
            summary_tr='Görünmemeli',
            body_tr='Gizli',
            is_published=False,
        )
        self.pub_note = Note.objects.create(
            slug='test-note',
            category='python',
            title_tr='Test Teknik Notu',
            title_en='Test Technical Note',
            summary_tr='Not özeti',
            summary_en='Note summary',
            body_tr='```python\nprint("merhaba")\n```',
            body_en='```python\nprint("hello")\n```',
            published_at=date(2026, 12, 1),
            is_published=True,
        )
        self.draft_note = Note.objects.create(
            slug='draft-note',
            category='python',
            title_tr='Taslak Not',
            summary_tr='Gizli',
            body_tr='Gizli',
            is_published=False,
        )

    def test_seeded_profile_exists(self):
        profile = SiteProfile.get_solo()
        self.assertEqual(profile.owner_name, 'Umut Kılıçtaş')
        self.assertTrue(Experience.objects.exists())
        self.assertTrue(Education.objects.exists())
        self.assertTrue(Certificate.objects.exists())

    def test_all_tr_and_en_routes_return_200(self):
        route_names = [
            'web:home_tr',
            'web:project_list_tr',
            'web:note_list_tr',
            'web:experience_tr',
            'web:certificates_tr',
            'web:contact_tr',
            'web:home_en',
            'web:project_list_en',
            'web:note_list_en',
            'web:experience_en',
            'web:certificates_en',
            'web:contact_en',
        ]
        for name in route_names:
            resp = self.client.get(reverse(name))
            self.assertEqual(resp.status_code, 200, f'{name} failed with {resp.status_code}')

        self.assertEqual(self.client.get('/robots.txt').status_code, 200)
        sitemap = self.client.get('/sitemap.xml')
        self.assertEqual(sitemap.status_code, 200)
        self.assertContains(sitemap, 'https://umutkilictas.tr/en/')

    def test_legacy_v1_routes_redirect_permanently(self):
        for old_path in ('/hakkimda/', '/deneyim-egitim/'):
            resp = self.client.get(old_path)
            self.assertEqual(resp.status_code, 301)

    def test_draft_items_are_hidden_and_return_404(self):
        proj_list = self.client.get(reverse('web:project_list_tr'))
        self.assertContains(proj_list, self.pub_project.title_tr)
        self.assertNotContains(proj_list, self.draft_project.title_tr)

        note_list = self.client.get(reverse('web:note_list_tr'))
        self.assertContains(note_list, self.pub_note.title_tr)
        self.assertNotContains(note_list, self.draft_note.title_tr)

        self.assertEqual(
            self.client.get(reverse('web:project_detail_tr', kwargs={'slug': self.draft_project.slug})).status_code,
            404,
        )
        self.assertEqual(
            self.client.get(reverse('web:note_detail_tr', kwargs={'slug': self.draft_note.slug})).status_code,
            404,
        )

    def test_bilingual_fallback_and_broken_tag_fix_in_detail(self):
        resp = self.client.get(reverse('web:project_detail_en', kwargs={'slug': self.pub_project.slug}))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Test GNN Projesi')
        self.assertContains(resp, 'PyTorch Geometric (GCN, GAT)')

    def test_htmx_partial_responses_omit_full_layout(self):
        proj_partial = self.client.get(
            reverse('web:project_list_tr') + '?cat=python-ml',
            HTTP_HX_REQUEST='true',
        )
        self.assertEqual(proj_partial.status_code, 200)
        self.assertNotContains(proj_partial, '<!DOCTYPE html>')
        self.assertContains(proj_partial, self.pub_project.title_tr)

        note_partial = self.client.get(
            reverse('web:note_list_en') + '?cat=python',
            HTTP_HX_REQUEST='true',
        )
        self.assertEqual(note_partial.status_code, 200)
        self.assertNotContains(note_partial, '<!DOCTYPE html>')
        self.assertContains(note_partial, self.pub_note.title_en)

    @override_settings(
        CONTACT_NOTIFY_EMAIL='notify@example.com',
        PORTFOLIO_EMAIL='iletisim@umutkilictas.tr',
        DEFAULT_FROM_EMAIL='iletisim@umutkilictas.tr',
    )
    def test_contact_form_classic_htmx_and_honeypot(self):
        resp = self.client.post(
            reverse('web:contact_tr'),
            {
                'name': 'Ali Yılmaz',
                'email': 'ali@example.com',
                'subject': 'Proje',
                'message': 'Merhaba Umut.',
                'hp_url': '',
            },
            follow=True,
        )
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(ContactMessage.objects.count(), 1)
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].to, ['notify@example.com'])
        self.assertEqual(mail.outbox[0].reply_to, ['ali@example.com'])

        htmx_resp = self.client.post(
            reverse('web:contact_en'),
            {
                'name': 'Jane Doe',
                'email': 'jane@example.com',
                'subject': 'Hello',
                'message': 'Nice portfolio.',
                'hp_url': '',
            },
            HTTP_HX_REQUEST='true',
        )
        self.assertEqual(htmx_resp.status_code, 200)
        self.assertNotContains(htmx_resp, '<!DOCTYPE html>')
        self.assertEqual(ContactMessage.objects.count(), 2)
        self.assertEqual(ContactMessage.objects.first().lang, 'en')
        self.assertEqual(len(mail.outbox), 2)

        self.client.post(
            reverse('web:contact_tr'),
            {
                'name': 'Bot',
                'email': 'bot@spam.invalid',
                'subject': 'Buy now',
                'message': 'Spam',
                'hp_url': 'http://spam.invalid',
            },
        )
        self.assertEqual(ContactMessage.objects.count(), 2)
        self.assertEqual(len(mail.outbox), 2)

    def test_admin_login_accessible(self):
        self.assertEqual(self.client.get('/admin/login/').status_code, 200)
