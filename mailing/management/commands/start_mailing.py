from django.conf import settings
from django.core.mail import send_mail
from django.core.management import BaseCommand, CommandError
from django.utils import timezone

from mailing.models import Mailing, MailingAttempt


class Command(BaseCommand):
    help = "Ручной запуск рассылки по её ID"

    def add_arguments(self, parser):
        parser.add_argument("mailing_id", type=int, help="ID рассылки")

    def handle(self, *args, **kwargs):
        now = timezone.now()
        mailing_id = kwargs["mailing_id"]
        try:
            mailing = Mailing.objects.get(pk=mailing_id)
        except Mailing.DoesNotExist:
            raise CommandError(f"Рассылка с ID {mailing_id} не найдена.")
        if not (mailing.start_time <= now <= mailing.end_time):
            raise CommandError(
                f"Нельзя запустить рассылку №{mailing_id}.\n"
                f"Текущее время {now.strftime('%d.%m.%Y %H:%M')}.\n"
                f"Данная рассылка не входит в диапазон времени с: [{mailing.start_time.strftime('%d.%m.%Y %H:%M')}"
                f" по {mailing.end_time.strftime('%d.%m.%Y %H:%M')}]."
            )
        recipients = mailing.recipients.all()
        message = mailing.message
        self.stdout.write(self.style.NOTICE(f"Запуск рассылки №{mailing_id}. Клиентов: {recipients.count()}"))
        for client in recipients:
            try:
                send_mail(
                    subject=message.subject,
                    message=message.body,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[client.email],
                    fail_silently=False,
                )

                MailingAttempt.objects.create(
                    mailing=mailing,
                    status=MailingAttempt.STATUS_SUCCESS,
                    server_response="Отправлено успешно",
                    attempt_datetime=now,
                )
                self.stdout.write(self.style.SUCCESS(f"Рассылка отправлена: {client.email}"))
            except Exception as e:
                MailingAttempt.objects.create(
                    mailing=mailing,
                    status=MailingAttempt.STATUS_FAIL,
                    server_response=str(e),
                    attempt_datetime=now,
                )

                self.stdout.write(self.style.ERROR(f"Ошибка отправки рассылки получателю: {client.email}" f"- {e}"))
        self.stdout.write(self.style.SUCCESS("Рассылка завершена."))
