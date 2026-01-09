from django.contrib import admin
from.models import*
# Register your models here.

admin.site.register(contactform)
admin.site.register(Product)
admin.site.register(indexes)

class OverBook(admin.ModelAdmin):
    list_display = ['name','phone','email','amount','message']
admin.site.register(Book,OverBook)























