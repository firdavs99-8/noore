from django.db import models
from django.utils.text import slugify


# =============================
# CATEGORY MODELI
# =============================
class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)
    image = models.ImageField(upload_to='categories/', blank=True, null=True)  # ⬅️ qo‘shildi
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.SET_NULL, related_name='children')

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name



# =============================
# TANLOVLAR (CHOICES)
# =============================
QUALITY_CHOICES = [
    ('premium', 'Premium'),
    ('standard', 'Standard'),
    ('budget', 'Budget'),
]

GENDER_CHOICES = [
    ('male', 'Erkaklar'),
    ('female', 'Ayollar'),
    ('unisex', 'Uniseks'),
    ('kids', 'Bolalar'),
]

CURRENCY_CHOICES = [
    ('uzs', 'UZS'),
    ('usd', 'USD'),
    ('eur', 'EUR'),
]


# =============================
# PRODUCT MODELI (YAGONA)
# =============================
class Product(models.Model):
    title = models.CharField(max_length=150, verbose_name="Mahsulot nomi")
    slug = models.SlugField(unique=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="products")
    price = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=3, choices=CURRENCY_CHOICES, default='uzs')
    quality = models.CharField(max_length=10, choices=QUALITY_CHOICES, default='standard')
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, default='unisex')
    color = models.CharField(max_length=30, blank=True, null=True)
    size = models.CharField(max_length=20, blank=True, null=True)
    brand = models.CharField(max_length=50, blank=True, null=True)
    material = models.CharField(max_length=50, blank=True, null=True)
    stock = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to='products/')
    description = models.TextField(blank=True, null=True)
    views_count = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Mahsulot"
        verbose_name_plural = "Mahsulotlar"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
