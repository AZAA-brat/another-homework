from django import forms

from .models import Profile


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ('avatar', 'bio')
        labels = {
            'avatar': 'Аватарка',
            'bio': 'О себе',
        }
        help_texts = {
            'avatar': 'JPG, PNG или WEBP, размером до 2 МБ.',
        }
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4}),
        }
