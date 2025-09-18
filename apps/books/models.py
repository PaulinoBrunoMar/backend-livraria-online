from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=512)
    authors = models.CharField(max_length=512, blank=True)
    category = models.CharField(max_length=200, blank=True)
    published_date = models.CharField(max_length=50, blank=True)
    cover_url = models.URLField(blank=True)
    synopsis = models.TextField(blank=True)
    pages = models.IntegerField(null=True, blank=True)
    publisher = models.CharField(max_length=200, blank=True)
    google_books_id = models.CharField(max_length=128, blank=True, null=True, unique=True)
    price = models.DecimalField(max_digits=8, decimal_places=2, default=0.0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title