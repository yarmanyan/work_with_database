from django.db import models
from django.utils.text import slugify


class Phone(models.Model):
    name = models.CharField(max_length=255, verbose_name="Название")
    price = models.IntegerField(verbose_name="Цена (руб)")
    image = models.URLField(verbose_name="Ссылка на изображение")
    release_date = models.DateField(verbose_name="Дата релиза")
    lte_exists = models.BooleanField(default=False, verbose_name="Поддержка LTE")
    slug = models.SlugField(max_length=255, unique=True, verbose_name="Слаг")

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        """Автоматически создаёт слаг из названия при сохранении"""
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = "Телефон"
        verbose_name_plural = "Телефоны"

# python manage.py makemigrations
# python manage.py migrate




