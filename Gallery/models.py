
from django.db import models


class Gallery(models.Model):
    photo_date = models.DateField(verbose_name='تاریخ تصویربرداری')

    place = models.ForeignKey(
        'Places.Place',
        on_delete=models.CASCADE,
        verbose_name='مکان'
    )

    image_name = models.CharField(
        max_length=100,
        verbose_name='نام تصویر'
    )

    title = models.CharField(
        max_length=200,
        verbose_name='عنوان تصویر'
    )

    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='children',
        verbose_name='تصویر والد'
    )

    class Meta:
        verbose_name = 'تصویر گالری'
        verbose_name_plural = 'تصاویر گالری'

    def __str__(self):
        return self.title
