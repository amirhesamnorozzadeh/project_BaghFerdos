
from django.db import models
from django.contrib.auth.models import User


class Memory(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name='کاربر'
    )

    memory_date = models.DateField(
        verbose_name='تاریخ خاطره'
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='تاریخ ثبت خاطره'
    )

    text = models.TextField(
        verbose_name='متن خاطره'
    )

    main_image = models.CharField(
        max_length=100,
        verbose_name='تصویر اصلی خاطره'
    )

    is_active = models.BooleanField(
        default=False,
        verbose_name='فعال/غیرفعال'
    )

    class Meta:
        verbose_name = 'خاطره'
        verbose_name_plural = 'خاطرات'

    def __str__(self):
        return f'خاطره {self.id} - {self.user.username}'


class MemoryGallery(models.Model):
    memory = models.ForeignKey(
        Memory,
        on_delete=models.CASCADE,
        verbose_name='خاطره'
    )

    image_name = models.CharField(
        max_length=100,
        verbose_name='نام تصویر'
    )

    class Meta:
        verbose_name = 'تصویر خاطره'
        verbose_name_plural = 'تصاویر خاطرات'

    def __str__(self):
        return self.image_name
