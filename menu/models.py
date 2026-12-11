from django.db import models

class MenuCategory(models.Model):
    name = models.CharField(max_length=100, verbose_name="Tên danh mục")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        verbose_name = "Danh mục menu"
        verbose_name_plural = "Danh mục menu"
        ordering = ['order']

    def __str__(self):
        return self.name

class MenuItem(models.Model):
    category = models.ForeignKey(MenuCategory, on_delete=models.CASCADE, related_name='items', verbose_name="Danh mục")
    name = models.CharField(max_length=200, verbose_name="Tên món")
    image = models.ImageField(upload_to='menu/', blank=True, verbose_name="Ảnh")
    description = models.TextField(blank=True, verbose_name="Mô tả")
    price = models.DecimalField(max_digits=10, decimal_places=0, verbose_name="Giá (VNĐ)")
    is_featured = models.BooleanField(default=False, verbose_name="Nổi bật")
    available = models.BooleanField(default=True, verbose_name="Còn phục vụ")

    class Meta:
        verbose_name = "Món"
        verbose_name_plural = "Thực đơn"

    def __str__(self):
        return self.name
