from django.db import models
from django.db.models import ForeignKey
from django.utils import timezone

class Place(models.Model):
    title = models.CharField(max_length=100,verbose_name='عنوان')
    description = models.TextField(verbose_name='توضیحات')
    main_image = models.CharField(max_length=100,verbose_name='تصویر')
    visit_day = models.DateTimeField(default=timezone.now,verbose_name='روز بازدید')
    visit_time = models.DateTimeField(default=timezone.now,verbose_name='تایم بازدید')
    rules = models.TextField(verbose_name='قوانین')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name='مکان'
        verbose_name_plural='مکان ها'


class VisitorType(models.Model):
    code = models.IntegerField(verbose_name='کد',null=True,blank=True)
    title = models.CharField(max_length=100, verbose_name='عنوان',null=True,blank=True)

    class Meta:
        verbose_name = 'نوع بازدیدکننده'
        verbose_name_plural = 'انواع بازدیدکننده'


class Ticket(models.Model):
    visitor_type = models.ForeignKey(VisitorType,on_delete=models.CASCADE,verbose_name='نوع بازدیدکننده')
    place = models.ForeignKey(Place,on_delete=models.CASCADE,verbose_name='مکان')
    price = models.IntegerField(verbose_name='قیمت')

    class Meta:
        verbose_name = 'بلیت'
        verbose_name_plural = 'بلیت‌ها'