from django.contrib import admin
from .models import Book

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('id','title','authors','published_date','publisher','price')
    search_fields = ('title','authors','publisher')
    list_filter = ('category','published_date')