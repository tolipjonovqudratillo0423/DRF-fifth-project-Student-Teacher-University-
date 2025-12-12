from django.contrib import admin
from .models import Univer,Teacher,Student

# Register your models here.

@admin.register(Univer)
class UniverAdmin(admin.ModelAdmin):
    list_display = ['name','slug']
    prepopulated_fields = {
        'slug':('name',)
    }
admin.site.register([Teacher,Student])