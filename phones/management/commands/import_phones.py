import csv
from django.core.management.base import BaseCommand
from phones.models import Phone
from django.utils.text import slugify


class Command(BaseCommand):
    help = 'Import phones from phones.csv'

    def add_arguments(self, parser):
        parser.add_argument('file_path', nargs='?', default='phones.csv', help='Path to CSV file')

    def handle(self, *args, **options):
        file_path = options['file_path']

        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                phones = list(csv.DictReader(file, delimiter=';'))

                for phone_data in phones:
                    phone, created = Phone.objects.get_or_create(
                        name=phone_data['name'],
                        defaults={
                            'price': int(phone_data['price']),
                            'image': phone_data['image'],
                            'release_date': phone_data['release_date'],
                            'lte_exists': phone_data['lte_exists'].lower() == 'true',
                            'slug': slugify(phone_data['name']),
                        }
                    )
                    if created:
                        self.stdout.write(self.style.SUCCESS(f'Добавлен: {phone.name}'))
                    else:
                        self.stdout.write(self.style.WARNING(f'Уже существует: {phone.name}'))

            self.stdout.write(self.style.SUCCESS('Импорт завершён!'))

        except FileNotFoundError:
            self.stdout.write(self.style.ERROR(f'Файл {file_path} не найден'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Ошибка: {e}'))