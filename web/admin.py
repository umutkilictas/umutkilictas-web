from django.contrib import admin

from .models import (
    Certificate,
    ContactMessage,
    Education,
    Experience,
    Note,
    Project,
    SiteProfile,
)

admin.site.site_header = 'umutkilictas.tr — Yönetim'
admin.site.site_title = 'umutkilictas.tr Admin'
admin.site.index_title = 'İçerik Yönetimi'


@admin.register(SiteProfile)
class SiteProfileAdmin(admin.ModelAdmin):
    list_display = ('owner_name', 'role_tr', 'show_availability', 'updated_at')
    fieldsets = (
        ('Genel', {'fields': ('owner_name', 'show_availability')}),
        ('Türkçe (Varsayılan)', {
            'fields': ('role_tr', 'location_tr', 'availability_tr', 'headline_tr', 'lede_tr', 'about_body_tr'),
        }),
        ('English (Boşsa TR kullanılır)', {
            'fields': ('role_en', 'location_en', 'availability_en', 'headline_en', 'lede_en', 'about_body_en'),
        }),
    )


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title_tr', 'category', 'year', 'diagram_type', 'featured', 'is_published', 'display_order')
    list_filter = ('category', 'is_published', 'featured', 'diagram_type')
    search_fields = ('title_tr', 'title_en', 'summary_tr', 'technologies')
    prepopulated_fields = {'slug': ('title_tr',)}
    list_editable = ('featured', 'is_published', 'display_order')
    fieldsets = (
        ('Genel & Yayın', {
            'fields': ('slug', 'category', 'year', 'technologies', 'diagram_type', 'cover_image', 'github_url', 'live_url', 'featured', 'is_published', 'display_order'),
        }),
        ('Türkçe İçerik (Markdown)', {
            'fields': ('title_tr', 'tag_tr', 'summary_tr', 'metrics_tr', 'body_tr'),
        }),
        ('English Content (Markdown)', {
            'classes': ('collapse',),
            'fields': ('title_en', 'tag_en', 'summary_en', 'metrics_en', 'body_en'),
        }),
    )


@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ('title_tr', 'category', 'published_at', 'is_published')
    list_filter = ('category', 'is_published', 'published_at')
    search_fields = ('title_tr', 'title_en', 'summary_tr', 'body_tr')
    prepopulated_fields = {'slug': ('title_tr',)}
    list_editable = ('is_published',)
    date_hierarchy = 'published_at'
    fieldsets = (
        ('Yayın Ayarları', {'fields': ('slug', 'category', 'published_at', 'is_published')}),
        ('Türkçe (Markdown)', {'fields': ('title_tr', 'summary_tr', 'body_tr')}),
        ('English (Markdown)', {
            'classes': ('collapse',),
            'fields': ('title_en', 'summary_en', 'body_en'),
        }),
    )


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('role_tr', 'organization_tr', 'period_tr', 'is_current', 'display_order')
    list_filter = ('is_current',)
    search_fields = ('role_tr', 'organization_tr', 'description_tr')
    list_editable = ('is_current', 'display_order')


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ('degree_tr', 'institution_tr', 'period', 'gpa_label_tr', 'display_order')
    list_editable = ('display_order',)


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ('name_tr', 'issuer', 'certificate_no', 'issue_date', 'is_published', 'display_order')
    list_filter = ('is_published', 'issuer')
    search_fields = ('name_tr', 'issuer', 'certificate_no')
    list_editable = ('is_published', 'display_order')


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'lang', 'is_read', 'created_at')
    list_filter = ('is_read', 'lang', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    list_editable = ('is_read',)
    readonly_fields = ('name', 'email', 'subject', 'message', 'lang', 'created_at')
