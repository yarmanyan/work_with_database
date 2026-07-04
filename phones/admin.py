from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Phone

@admin.register(Phone)
class PhoneAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'release_date', 'lte_exists']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']
    list_filter = ['lte_exists', 'release_date']
