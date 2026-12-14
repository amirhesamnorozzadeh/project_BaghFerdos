from django.db import models
from django.db.models import ForeignKey
from django.utils import timezone
from django.contrib.auth.models import User

class Author(models.Model):
    name = models.CharField(max_length=100,verbose_name='نام')
    family_name = models.CharField(max_length=100,verbose_name='نام خانوادگی')
    is_active = models.BooleanField(default=True,verbose_name='فعال/غیرفعال')
    email = models.EmailField(max_length=100,verbose_name='ایمیل')
    mobile_number = models.CharField(max_length=11,verbose_name='شماره موبایل')
    def __str__(self):
        return f'{self.name}\t {self.family_name}\t '

    class Meta:
        verbose_name='نویسنده'
        verbose_name_plural='نویسندگان'


class ArticleGroup(models.Model):
    name = models.CharField(max_length=100,verbose_name='')

    class Meta:
        verbose_name = 'گروه مقاله'
        verbose_name_plural = 'گروه‌های مقاله'

    def __str__(self):
        return f'{self.name}\t'


class Article(models.Model):
    article_group = models.ForeignKey(ArticleGroup,on_delete=models.CASCADE,verbose_name='کد گروه مقاله')
    author = models.ForeignKey(Author,on_delete=models.CASCADE,verbose_name='کد نویسنده')
    image_name = models.CharField(max_length=100,verbose_name='تصویر اصلی')
    title = models.CharField(max_length=100,verbose_name='عنوان')
    description = models.TextField(verbose_name='متن خلاصه')
    created_at = models.DateTimeField(auto_now_add=True,verbose_name='تاریخ ثبت')
    published_at = models.DateTimeField(default=timezone.now,verbose_name='زمان انتشار')
    updated_at = models.DateTimeField(auto_now=True,verbose_name='زمان بروزرسانی')
    is_active = models.BooleanField(default=False,verbose_name='فعال/غیرفعال')
    main_text = models.TextField(verbose_name='متن اصلی مقاله')
    keywords = models.CharField(max_length=500, verbose_name='کلمات کلیدی')
    pdf_file = models.CharField(max_length=255, verbose_name='نام فایل PDF')
    views_count = models.IntegerField(default=0, verbose_name='تعداد بازدید')
    sources = models.TextField(verbose_name='منابع')
    class Meta:
        verbose_name='مقاله'
        verbose_name_plural='مقالات'

    def __str__(self):
        return self.title


class Gallery(models.Model):
    article = models.ForeignKey(
        Article,
        on_delete=models.CASCADE,
        verbose_name='مقاله'
    )

    image = models.CharField(
        max_length=100,
        verbose_name='تصویر'
    )

    class Meta:
        verbose_name = 'تصویر مقاله'
        verbose_name_plural = 'تصاویر مقالات'


class RateTheArticle(models.Model):
    article = models.ForeignKey(Article,on_delete=models.CASCADE,verbose_name='کد مقاله')
    user = models.ForeignKey(User,on_delete=models.CASCADE,verbose_name='کد کاربر')
    rating = models.IntegerField(verbose_name='مقدار امتیاز')

    def __str__(self):
        return f'{self.article} {self.user} {self.rating}'

    class Meta:
        verbose_name = 'امتیاز '
        verbose_name_plural = 'امتیازات'