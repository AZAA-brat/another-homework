import base64
import tempfile

from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse

ONE_PIXEL_PNG = base64.b64decode(
    'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAADElEQVR4nGP4z8AAAAMBAQDJ/pLvAAAAAElFTkSuQmCC'
)
TEMP_MEDIA_ROOT = tempfile.mkdtemp()


@override_settings(MEDIA_ROOT=TEMP_MEDIA_ROOT)
class ProfileTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='buyer', password='testpass123')

    def test_profile_is_created_with_user(self):
        self.assertTrue(hasattr(self.user, 'profile'))

    def test_avatar_is_shown_in_site_menu(self):
        self.client.force_login(self.user)
        self.client.post(
            reverse('profile_edit'),
            {'avatar': SimpleUploadedFile('me.png', ONE_PIXEL_PNG, 'image/png'), 'bio': ''},
        )

        self.user.refresh_from_db()
        self.assertTrue(self.user.profile.avatar.name.startswith('avatars/'))

        response = self.client.get(reverse('product_list'))
        self.assertContains(response, 'class="avatar"')
        self.assertContains(response, self.user.profile.avatar.url)

    def test_profile_form_rejects_unsupported_avatar(self):
        self.client.force_login(self.user)
        response = self.client.post(
            reverse('profile_edit'),
            {'avatar': SimpleUploadedFile('me.gif', ONE_PIXEL_PNG, 'image/gif'), 'bio': ''},
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Разрешены только файлы JPG, PNG и WEBP.')
