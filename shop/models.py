from django.db import models


class Category(models.Model):
    name = models.CharField('Название', max_length=100)
    slug = models.SlugField('Slug', unique=True)

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['name']

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField('Название', max_length=200)
    price = models.DecimalField('Цена (₽)', max_digits=10, decimal_places=2)
    description = models.TextField('Описание')
    image = models.URLField('URL изображения', max_length=500)
    category = models.ForeignKey(
        Category, on_delete=models.CASCADE,
        related_name='products', verbose_name='Категория'
    )
    featured = models.BooleanField('Избранное', default=False)
    in_stock = models.BooleanField('В наличии', default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    def price_formatted(self):
        return f'{int(self.price):,} ₽'.replace(',', '\u00a0')


class Cart(models.Model):
    session_key = models.CharField('Сессия', max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Корзина'
        verbose_name_plural = 'Корзины'

    def __str__(self):
        return f'Корзина ({self.session_key[:12]}...)'

    @property
    def total(self):
        return sum(item.subtotal for item in self.items.all())

    @property
    def total_formatted(self):
        return f'{int(self.total):,} ₽'.replace(',', '\u00a0')

    @property
    def item_count(self):
        return sum(item.quantity for item in self.items.all())


class CartItem(models.Model):
    cart = models.ForeignKey(
        Cart, on_delete=models.CASCADE,
        related_name='items', verbose_name='Корзина'
    )
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE,
        verbose_name='Товар'
    )
    quantity = models.PositiveIntegerField('Количество', default=1)

    class Meta:
        verbose_name = 'Позиция корзины'
        verbose_name_plural = 'Позиции корзины'
        unique_together = ('cart', 'product')

    def __str__(self):
        return f'{self.quantity} × {self.product.name}'

    @property
    def subtotal(self):
        return self.product.price * self.quantity

    @property
    def subtotal_formatted(self):
        return f'{int(self.subtotal):,} ₽'.replace(',', '\u00a0')
