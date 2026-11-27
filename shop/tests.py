import base64
import tempfile

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse

from .forms import ProductForm
from .models import Product

ONE_PIXEL_PNG = base64.b64decode(
    'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAADElEQVR4nGP4z8AAAAMBAQDJ/pLvAAAAAElFTkSuQmCC'
)
TEMP_MEDIA_ROOT = tempfile.mkdtemp()


def valid_form(files):
    return ProductForm(
        data={'name': 'Тестовый товар', 'price': '10.00', 'description': ''},
        files=files,
    )


@override_settings(MEDIA_ROOT=TEMP_MEDIA_ROOT)
class ProductFormTests(TestCase):
    def test_accepts_png(self):
        form = valid_form({'image': SimpleUploadedFile('item.png', ONE_PIXEL_PNG, 'image/png')})
        self.assertTrue(form.is_valid(), form.errors)

    def test_rejects_unsupported_extension(self):
        form = valid_form({'image': SimpleUploadedFile('item.gif', ONE_PIXEL_PNG, 'image/gif')})
        self.assertFalse(form.is_valid())
        self.assertIn('image', form.errors)
        self.assertIn('JPG', str(form.errors['image']))

    def test_rejects_file_larger_than_2mb(self):
        big_file = ONE_PIXEL_PNG + b'\x00' * (2 * 1024 * 1024)
        form = valid_form({'image': SimpleUploadedFile('item.jpg', big_file, 'image/jpeg')})
        self.assertFalse(form.is_valid())
        self.assertIn('image', form.errors)
        self.assertIn('2 МБ', str(form.errors['image']))


@override_settings(MEDIA_ROOT=TEMP_MEDIA_ROOT)
class ProductPagesTests(TestCase):
    def test_add_product_page_accepts_uploaded_file(self):
        response = self.client.post(
            reverse('product_add'),
            {
                'name': 'Товар с фото',
                'price': '199.00',
                'description': 'Описание',
                'image': SimpleUploadedFile('item.webp', ONE_PIXEL_PNG, 'image/webp'),
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Product.objects.count(), 1)

    def test_form_shows_validation_error(self):
        response = self.client.post(
            reverse('product_add'),
            {
                'name': 'Товар',
                'price': '199.00',
                'image': SimpleUploadedFile('item.gif', ONE_PIXEL_PNG, 'image/gif'),
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Разрешены только файлы JPG, PNG и WEBP.')
