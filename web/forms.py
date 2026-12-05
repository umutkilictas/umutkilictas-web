from django import forms

from .i18n import get_ui
from .models import ContactMessage


class ContactForm(forms.ModelForm):
    """
    Bilingual contact form without Bootstrap classes.
    Uses a hidden 'hp_url' honeypot field to silently discard spam bots
    while avoiding browser autofill collisions with common field names.
    """

    hp_url = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'tabindex': '-1',
            'autocomplete': 'new-password',
            'aria-hidden': 'true',
        }),
    )

    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'field-input', 'autocomplete': 'name'}),
            'email': forms.EmailInput(attrs={'class': 'field-input', 'autocomplete': 'email'}),
            'subject': forms.TextInput(attrs={'class': 'field-input'}),
            'message': forms.Textarea(attrs={'class': 'field-input field-textarea', 'rows': 5}),
        }

    def __init__(self, *args, lang: str = 'tr', **kwargs):
        super().__init__(*args, **kwargs)
        ui = get_ui(lang)
        self.fields['name'].label = ui['form_name']
        self.fields['email'].label = ui['form_email']
        self.fields['subject'].label = ui['form_subject']
        self.fields['message'].label = ui['form_message']

        self.fields['name'].widget.attrs['placeholder'] = ui['form_name_ph']
        self.fields['email'].widget.attrs['placeholder'] = ui['form_email_ph']
        self.fields['subject'].widget.attrs['placeholder'] = ui['form_subject_ph']
        self.fields['message'].widget.attrs['placeholder'] = ui['form_message_ph']
