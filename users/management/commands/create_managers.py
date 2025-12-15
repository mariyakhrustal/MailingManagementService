from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Создаёт группу Managers и назначает ей права"

    def handle(self, *args, **options):
        managers_group, created = Group.objects.get_or_create(name="Managers")

        permissions = [
            Permission.objects.get(codename="view_mailing"),
            Permission.objects.get(codename="can_disable_mailing"),
            Permission.objects.get(codename="view_message"),
            Permission.objects.get(codename="view_recipient"),
            Permission.objects.get(codename="view_user"),
            Permission.objects.get(codename="change_user"),
        ]

        managers_group.permissions.set(permissions)
        managers_group.save()

        if created:
            self.stdout.write(self.style.SUCCESS("Группа 'Managers' создана и заполнена правами"))
        else:
            self.stdout.write(self.style.SUCCESS("Группа 'Managers' уже существовала, права обновлены"))
