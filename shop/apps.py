from django.apps import AppConfig


class ShopConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'shop'
    verbose_name = 'Магазин'

    def ready(self):
        from django.db.models.signals import post_migrate
        post_migrate.connect(seed_initial_data, sender=self)


def seed_initial_data(sender, **kwargs):
    try:
        from .models import Category, Product
        if Category.objects.exists():
            return

        cat_outerwear = Category.objects.create(name='Верхняя одежда', slug='outerwear')
        cat_dresses = Category.objects.create(name='Платья', slug='dresses')
        cat_trousers = Category.objects.create(name='Брюки', slug='trousers')
        cat_accessories = Category.objects.create(name='Аксессуары', slug='accessories')

        products_data = [
            {
                'name': 'Пальто Silhouette',
                'price': 89000,
                'description': 'Оверсайз пальто из итальянской шерсти. Строгий силуэт, глубокие карманы, потайные пуговицы. Создано для тех, кто ценит тишину в одежде.',
                'image': 'https://images.unsplash.com/photo-1539533018447-63fcce2678e3?w=800&q=90&fit=crop',
                'category': cat_outerwear,
                'featured': True,
            },
            {
                'name': 'Тренч Oblique',
                'price': 67000,
                'description': 'Классический тренч переосмыслен. Асимметричный воротник, пояс с ручной строчкой, ткань с водоотталкивающей пропиткой.',
                'image': 'https://images.unsplash.com/photo-1544022613-e87ca75a784a?w=800&q=90&fit=crop',
                'category': cat_outerwear,
                'featured': True,
            },
            {
                'name': 'Платье Column',
                'price': 54000,
                'description': 'Платье-колонна из шёлкового крепа. Падает вертикально, следует за телом. Невидимая молния сзади. Минимализм как высказывание.',
                'image': 'https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?w=800&q=90&fit=crop',
                'category': cat_dresses,
                'featured': True,
            },
            {
                'name': 'Платье Veil',
                'price': 48000,
                'description': 'Полупрозрачное платье из органзы двойного слоя. Игра между видимым и скрытым. Ручная обработка края.',
                'image': 'https://images.unsplash.com/photo-1490481651871-ab68de25d43d?w=800&q=90&fit=crop',
                'category': cat_dresses,
                'featured': False,
            },
            {
                'name': 'Брюки Arc',
                'price': 38000,
                'description': 'Широкие брюки с высокой посадкой из шерсти-фланели. Стрелки прострочены вручную. Свободный крой, точная посадка.',
                'image': 'https://images.unsplash.com/photo-1509631179647-0177331693ae?w=800&q=90&fit=crop',
                'category': cat_trousers,
                'featured': True,
            },
            {
                'name': 'Брюки Void',
                'price': 32000,
                'description': 'Прямые брюки из технического нейлона. Функциональный крой, минималистичная деталировка.',
                'image': 'https://images.unsplash.com/photo-1529139574466-a303027c1d8b?w=800&q=90&fit=crop',
                'category': cat_trousers,
                'featured': False,
            },
            {
                'name': 'Перчатки Edge',
                'price': 18000,
                'description': 'Перчатки из нэппы ягнёнка. Удлинённые манжеты, ни единого шва снаружи. Изысканность в деталях.',
                'image': 'https://images.unsplash.com/photo-1584917865442-de89df76afd3?w=800&q=90&fit=crop',
                'category': cat_accessories,
                'featured': False,
            },
            {
                'name': 'Шарф Mist',
                'price': 24000,
                'description': 'Шарф из кашемира двойного плетения. 220 × 70 см. Пять сезонных оттенков. Тепло без лишнего объёма.',
                'image': 'https://images.unsplash.com/photo-1601924994987-69e26d50dc26?w=800&q=90&fit=crop',
                'category': cat_accessories,
                'featured': True,
            },
        ]

        for data in products_data:
            Product.objects.create(**data)

    except Exception:
        pass
