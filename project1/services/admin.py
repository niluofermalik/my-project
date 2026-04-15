from django.contrib import admin
from .models import Service


class ServiceAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'price', 'description')
    search_fields = ('name', 'category')
    list_filter = ('category',)
    ordering = ('id',)


admin.site.register(Service, ServiceAdmin)
