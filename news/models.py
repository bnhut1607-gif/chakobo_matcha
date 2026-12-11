from django.db import models

class NewsCategory(models.Model):
    title = models.CharField(max_length=200, verbose_name="Loại tin tức")

    class Meta:
        verbose_name = "Loại tin tức"
        verbose_name_plural = "Loại tin tức"

    def __str__(self):
        return self.title

class News(models.Model):
    category = models.ForeignKey(NewsCategory, on_delete=models.CASCADE, verbose_name="Loại")
    title = models.CharField(max_length=200, verbose_name="Tiêu đề")
    content_1 = models.TextField(blank=True, verbose_name="Nội dung 1")
    content_2 = models.TextField(blank=True, verbose_name="Nội dung 2")
    image_1 = models.ImageField(upload_to='news/', blank=True, null=True, verbose_name="Ảnh 1")
    image_2 = models.ImageField(upload_to='news/', blank=True, null=True, verbose_name="Ảnh 2")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Tin tức"
        verbose_name_plural = "Tin tức"
        ordering = ['-created_at']

    def __str__(self):
        return self.title

class PolicyPage(models.Model):
    pass
