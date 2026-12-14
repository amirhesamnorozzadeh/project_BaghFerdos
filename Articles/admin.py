from django.contrib import admin

from apps.Articles.models import *


admin.site.register(Article)
admin.site.register(Author)
admin.site.register(ArticleGroup)
admin.site.register(Gallery)
admin.site.register(RateTheArticle)