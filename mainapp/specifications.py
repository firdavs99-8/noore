# mainapp/serializers.py
from rest_framework import serializers
from .models import Brand, Supplier, Category, MenClothing, WomenClothing, KidsClothing, ProductImage

class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supplier
        fields = ('id', 'name', 'slug', 'contact_email', 'contact_phone', 'website', 'is_active')

class BrandSerializer(serializers.ModelSerializer):
    supplier = SupplierSerializer(read_only=True)
    class Meta:
        model = Brand
        fields = ('id', 'name', 'slug', 'logo', 'cover', 'country', 'tagline', 'description', 'website', 'is_featured', 'supplier')

class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ('id', 'image', 'alt_text', 'order')

class ProductListSerializer(serializers.Serializer):
    """
    Generic product serializer for simple listing (we'll support multiple models via view logic)
    """
    id = serializers.IntegerField()
    title = serializers.CharField()
    slug = serializers.CharField()
    price = serializers.DecimalField(max_digits=9, decimal_places=2)
    main_image = serializers.ImageField()
    brand_name = serializers.CharField(allow_null=True)
    category_name = serializers.CharField()
