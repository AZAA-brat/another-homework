from pathlib import Path

from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

ALLOWED_IMAGE_EXTENSIONS = ('.jpg', '.jpeg', '.png', '.webp')
MAX_IMAGE_SIZE = 2 * 1024 * 1024  # 2 МБ


def validate_image(value):
    """Разрешает только JPG, PNG и WEBP размером до 2 МБ."""
    extension = Path(value.name).suffix.lower()
    if extension not in ALLOWED_IMAGE_EXTENSIONS:
        raise ValidationError(
            _('Разрешены только файлы JPG, PNG и WEBP.'),
            code='unsupported_extension',
        )

    if value.size > MAX_IMAGE_SIZE:
        raise ValidationError(
            _('Размер файла не должен превышать 2 МБ.'),
            code='file_too_large',
        )
