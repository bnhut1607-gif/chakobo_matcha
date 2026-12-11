# accounts/management/commands/setup_groups.py
from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType

class Command(BaseCommand):
    help = 'Tạo Groups và Permissions mặc định'

    def handle(self, *args, **kwargs):
        # ── Group: staff ──
        staff_group, _ = Group.objects.get_or_create(name='staff')
        # Staff có thể xem/sửa orders, menu, news — không xóa, không vào admin user
        staff_perms_codenames = [
            'view_order', 'change_order',
            'view_menuitem', 'add_menuitem', 'change_menuitem',
            'view_news', 'add_news', 'change_news',
            'view_product', 'add_product', 'change_product',
        ]
        staff_perms = Permission.objects.filter(codename__in=staff_perms_codenames)
        staff_group.permissions.set(staff_perms)

        # ── Group: admin ──
        admin_group, _ = Group.objects.get_or_create(name='admin')
        # Admin có toàn quyền
        admin_group.permissions.set(Permission.objects.all())

        self.stdout.write(self.style.SUCCESS('✅ Groups đã được tạo thành công!'))