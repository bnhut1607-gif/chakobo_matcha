from django.db import models

class PolicyPage(models.Model):
    PAGE_CHOICES = [
        ('service', 'Điều khoản dịch vụ'),
        ('privacy', 'Chính sách bảo mật'),
        ('payment', 'Chính sách thanh toán'),
        ('refund', 'Chính sách hoàn trả'),
    ]
    page_type = models.CharField(max_length=20, choices=PAGE_CHOICES, unique=True, verbose_name="Loại trang")
    title = models.CharField(max_length=200, verbose_name="Tiêu đề")
    content = models.TextField(verbose_name="Nội dung")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Trang chính sách"
        verbose_name_plural = "Trang chính sách"

    def __str__(self):
        return self.title
