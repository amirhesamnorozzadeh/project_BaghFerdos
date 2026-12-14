from django.db import models


class WorkshopStatus(models.Model):
    code = models.IntegerField(verbose_name='کد وضعیت')
    title = models.CharField(max_length=100, verbose_name='عنوان وضعیت')

    class Meta:
        verbose_name = 'وضعیت کارگاه'
        verbose_name_plural = 'وضعیت‌های کارگاه'

    def __str__(self):
        return self.title


class Workshop(models.Model):
    title = models.CharField(max_length=200, verbose_name='عنوان کارگاه')
    workshop_date = models.DateTimeField(verbose_name='تاریخ و ساعت برگزاری')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ثبت')
    status = models.ForeignKey(
        WorkshopStatus,
        on_delete=models.CASCADE,
        verbose_name='وضعیت کارگاه'
    )
    instructor_name = models.CharField(max_length=150, verbose_name='نام مدرس')
    description = models.TextField(verbose_name='توضیحات')
    location = models.CharField(max_length=200, verbose_name='مکان برگزاری')
    report = models.TextField(blank=True, verbose_name='گزارش کارگاه')
    views_count = models.IntegerField(default=0, verbose_name='تعداد بازدید')

    class Meta:
        verbose_name = 'کارگاه'
        verbose_name_plural = 'کارگاه‌ها'

    def __str__(self):
        return self.title


class WorkshopGallery(models.Model):
    workshop = models.ForeignKey(
        Workshop,
        on_delete=models.CASCADE,
        verbose_name='کارگاه'
    )
    image_name = models.CharField(max_length=100, verbose_name='نام تصویر')

    class Meta:
        verbose_name = 'تصویر کارگاه'
        verbose_name_plural = 'تصاویر کارگاه‌ها'

    def __str__(self):
        return self.image_name
