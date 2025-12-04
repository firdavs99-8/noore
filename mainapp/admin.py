from django.contrib import admin
from .models import Category, Product


# -----------------------------
#  CATEGORY ADMIN
# -----------------------------
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'parent')
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ('name',)
    list_filter = ('parent',)
    ordering = ('name',)
    fields = ('name', 'slug', 'parent', 'image')  # ⬅️ qo‘shildi



# -----------------------------
#  PRODUCT ADMIN
# -----------------------------
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # faqat mavjud maydonlarni ishlatamiz
    list_display = ('title', 'category', 'price', 'currency', 'created_at')
    list_filter = ('category', 'currency')
    search_fields = ('title', 'description', 'category__name')
    prepopulated_fields = {"slug": ("title",)}
    
    # faqat mavjud maydonlarni qo‘yamiz
    readonly_fields = ('views_count', 'created_at')

    ordering = ('-created_at',)

    fieldsets = (
        ('Asosiy maʼlumotlar', {
            'fields': ('title', 'slug', 'category', 'image', 'description')
        }),
        ('Narx maʼlumotlari', {
            'fields': ('price', 'currency')
        }),
        ('Qo‘shimcha maʼlumotlar', {
            'fields': ('views_count', 'created_at')
        }),
    )
