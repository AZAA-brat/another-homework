from django import forms

from .models import Product


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ('name', 'description', 'price', 'image')
        labels = {
            'name': 'Название товара',
            'description': 'Описание',
            'price': 'Цена, ₽',
            'image': 'Фото товара',
        }
        help_texts = {
            'image': 'JPG, PNG или WEBP, размером до 2 МБ.',
        }
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }
