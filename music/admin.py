from django.contrib import admin

# Register your models here.
from django.contrib import admin
from django.contrib import admin
from .models import Category,Song,Artist

admin.site.register(Category)
admin.site.register(Song)
admin.site.register(Artist)

