from django.db import models

class AboutSection(models.Model):
    title = models.CharField(max_length=200, default="Về Cha Kobo")
    desc_1 = models.TextField(blank=True, verbose_name="Đoạn mô tả 1")
    desc_2 = models.TextField(blank=True, verbose_name="Đoạn mô tả 2")
    desc_3 = models.TextField(blank=True, verbose_name="Đoạn mô tả 3")
    image_1 = models.ImageField(upload_to='about/', blank=True, verbose_name="Ảnh chính")
    image_2 = models.ImageField(upload_to='about/', blank=True, verbose_name="Ảnh phụ 1")
    image_3 = models.ImageField(upload_to='about/', blank=True, verbose_name="Ảnh phụ 2")

    class Meta:
        verbose_name = "Giới thiệu"
        verbose_name_plural = "Giới thiệu"

    def __str__(self):
        return self.title

class CoreValue(models.Model):
    icon = models.CharField(max_length=50, default="leaf", verbose_name="Icon FA")
    title = models.CharField(max_length=200, verbose_name="Tiêu đề")
    description = models.TextField(verbose_name="Mô tả")

    class Meta:
        verbose_name = "Giá trị cốt lõi"
        verbose_name_plural = "Giá trị cốt lõi"

    def __str__(self):
        return self.title

class BrandStory(models.Model):
    label = models.CharField(max_length=100, default="Hành trình của chúng tôi", verbose_name="Nhãn nhỏ")
    title = models.CharField(max_length=255, default="Câu chuyện thương hiệu", verbose_name="Tiêu đề")
    image = models.ImageField(upload_to='brand_story/', verbose_name="Ảnh đại diện")
    badge_number = models.CharField(max_length=10, default="5+", verbose_name="Badge số")
    badge_label = models.CharField(max_length=50, default="Năm tâm huyết", verbose_name="Badge nhãn")
    intro_text = models.TextField(verbose_name="Đoạn giới thiệu")
    closing_quote = models.TextField(verbose_name="Câu kết")
    brand_name = models.CharField(max_length=100, default="Cha Kobo", verbose_name="Tên thương hiệu")
    brand_tagline = models.CharField(max_length=255, default="Premium Matcha & Concept Space 🍵", verbose_name="Tagline")
    is_active = models.BooleanField(default=True, verbose_name="Hiển thị")

    class Meta:
        verbose_name = "Câu chuyện thương hiệu"
        verbose_name_plural = "Câu chuyện thương hiệu"

    def __str__(self):
        return self.title

class BrandStoryPoint(models.Model):
    brand_story = models.ForeignKey(BrandStory, on_delete=models.CASCADE, related_name='points')
    icon = models.CharField(max_length=50, default="leaf", verbose_name="Icon")
    content = models.TextField(verbose_name="Nội dung")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        verbose_name = "Điểm nội dung"
        verbose_name_plural = "Các điểm nội dung"
        ordering = ['order']
