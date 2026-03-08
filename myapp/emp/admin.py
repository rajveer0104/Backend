from django.contrib import admin
from .models import *
# Register your models here.
class EmpAdmin(admin.ModelAdmin):
    list_display=('name','working','department')
    list_editable=('working',)

admin.site.register(Emp,EmpAdmin)
admin.site.register(Testimonials)

