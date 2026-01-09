from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=255, verbose_name="Заголовок")
    author = models.CharField(max_length=255, verbose_name="Автор")
    description = models.TextField(verbose_name="Опис")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Ціна")
    stock_count = models.IntegerField(verbose_name="Кількість на складі")
    published_date = models.DateField(verbose_name="Дата публікації")
    is_available = models.BooleanField(default=True, verbose_name="В наявності")

    def __str__(self):
        return f"{self.title} — {self.author}"



