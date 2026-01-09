from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'author',
        'price',
        'published_date',
        'is_available',
    )

    list_filter = (
        'is_available',
        'published_date',
    )

    search_fields = (
        'title',
        'description',
    )

    ordering = (
        '-published_date',
        'title',
    )

    # 🔐 Захист price та published_date
    def get_readonly_fields(self, request, obj=None):
        # Якщо об'єкт вже існує — робимо поля readonly
        if obj:
            return ('price', 'published_date')
        # Якщо створюємо нову книгу — поля редаговани
        return ()


