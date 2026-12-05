from django.urls import path
from django.views.generic import RedirectView

from . import views

app_name = 'web'

urlpatterns = [
    path('', views.home_view, {'lang': 'tr'}, name='home_tr'),
    path('projeler/', views.project_list_view, {'lang': 'tr'}, name='project_list_tr'),
    path('projeler/<slug:slug>/', views.project_detail_view, {'lang': 'tr'}, name='project_detail_tr'),
    path('notlar/', views.note_list_view, {'lang': 'tr'}, name='note_list_tr'),
    path('notlar/<slug:slug>/', views.note_detail_view, {'lang': 'tr'}, name='note_detail_tr'),
    path('deneyim/', views.experience_view, {'lang': 'tr'}, name='experience_tr'),
    path('sertifikalar/', views.certificates_view, {'lang': 'tr'}, name='certificates_tr'),
    path('iletisim/', views.contact_view, {'lang': 'tr'}, name='contact_tr'),

    path('en/', views.home_view, {'lang': 'en'}, name='home_en'),
    path('en/projects/', views.project_list_view, {'lang': 'en'}, name='project_list_en'),
    path('en/projects/<slug:slug>/', views.project_detail_view, {'lang': 'en'}, name='project_detail_en'),
    path('en/notes/', views.note_list_view, {'lang': 'en'}, name='note_list_en'),
    path('en/notes/<slug:slug>/', views.note_detail_view, {'lang': 'en'}, name='note_detail_en'),
    path('en/experience/', views.experience_view, {'lang': 'en'}, name='experience_en'),
    path('en/certificates/', views.certificates_view, {'lang': 'en'}, name='certificates_en'),
    path('en/contact/', views.contact_view, {'lang': 'en'}, name='contact_en'),

    path('hakkimda/', RedirectView.as_view(pattern_name='web:experience_tr', permanent=True)),
    path('deneyim-egitim/', RedirectView.as_view(pattern_name='web:experience_tr', permanent=True)),
]
