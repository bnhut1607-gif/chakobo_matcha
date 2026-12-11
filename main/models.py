from django.db import models

class HeroSlide(models.Model):
    title = models.CharField(max_length=255, verbose_name="Tiêu đề")
    subtitle = models.TextField(blank=True, verbose_name="Phụ đề")
    image = models.ImageField(upload_to='hero/', verbose_name="Ảnh nền")
    button_text = models.CharField(max_length=100, blank=True, verbose_name="Nút CTA")
    button_link = models.CharField(max_length=255, blank=True, verbose_name="Link nút")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        verbose_name = "Slide Hero"
        verbose_name_plural = "Slides Hero"
        ordering = ['order']

    def __str__(self):
        return self.title
