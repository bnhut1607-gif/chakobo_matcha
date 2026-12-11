from django.db import models
from django.utils.text import slugify

class ProductCategory(models.Model):
    name = models.CharField(max_length=100, verbose_name="Tên danh mục")
    class Meta:
        verbose_name = "Danh mục sản phẩm"
        verbose_name_plural = "Danh mục sản phẩm"
    def __str__(self):
        return self.name

class Product(models.Model):
    category = models.ForeignKey(ProductCategory, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Danh mục")
    title = models.CharField(max_length=200, verbose_name="Tên sản phẩm")
    slug = models.SlugField(max_length=220, unique=False, blank=True, verbose_name="Slug URL")
    image = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="Ảnh chính")
    image_2 = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="Ảnh phụ 1")
    image_3 = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="Ảnh phụ 2")
    image_4 = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="Ảnh phụ 3")
    description = models.TextField(blank=True, verbose_name="Mô tả ngắn")
    detail = models.TextField(blank=True, verbose_name="Mô tả chi tiết")
    usage = models.TextField(blank=True, verbose_name="Hướng dẫn sử dụng")
    ingredients = models.TextField(blank=True, verbose_name="Thành phần / Xuất xứ")
    weight = models.CharField(max_length=50, blank=True, verbose_name="Trọng lượng / Quy cách")
    origin = models.CharField(max_length=100, blank=True, verbose_name="Xuất xứ")
    price = models.DecimalField(max_digits=10, decimal_places=0, verbose_name="Giá (VNĐ)")
    price_original = models.DecimalField(max_digits=10, decimal_places=0, blank=True, null=True, verbose_name="Giá gốc (nếu giảm giá)")
    is_featured = models.BooleanField(default=False, verbose_name="Nổi bật")
    available = models.BooleanField(default=True, verbose_name="Còn hàng")
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)

    class Meta:
        verbose_name = "Sản phẩm"
        verbose_name_plural = "Sản phẩm"

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title) or f"product-{self.pk or 0}"
        super().save(*args, **kwargs)

    def get_discount_percent(self):
        if self.price_original and self.price_original > self.price:
            return int((1 - self.price / self.price_original) * 100)
        return 0

    def get_images(self):
        return [f for f in [self.image, self.image_2, self.image_3, self.image_4] if f and f.name]
