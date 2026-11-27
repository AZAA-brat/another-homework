from django.contrib.auth.models import User
from django.db import models

from common.validators import validate_image


class Profile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile',
        verbose_name='Пользователь',
    )
    avatar = models.ImageField(
        'Аватарка',
        upload_to='avatars/',
        validators=[validate_image],
        blank=True,
    )
    bio = models.TextField('О себе', blank=True)

    class Meta:
        verbose_name = 'профиль'
        verbose_name_plural = 'профили'

    def __str__(self):
        return f'Профиль: {self.user.username}'
