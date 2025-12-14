from django.db import models
from django.utils import timezone

from users.models import User


class Recipient(models.Model):
    email = models.EmailField(unique=True, verbose_name="Почта")
    full_name = models.CharField(max_length=255, verbose_name="ФИО")
    comment = models.TextField(blank=True, null=True, verbose_name="Комментарий")
    owner = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True, related_name="recipients")

    def __str__(self):
        return f"{self.full_name}: {self.email}"

    class Meta:
        verbose_name = "Получатель рассылки"
        verbose_name_plural = "Получатели рассылки"
        permissions = [
            ("can_view_all_recipients", "Can view all recipients"),
        ]


class Message(models.Model):
    subject = models.CharField(max_length=255, verbose_name="Тема письма")
    body = models.TextField(blank=True, null=True, verbose_name="Тело письма")
    owner = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True, related_name="messages")

    def __str__(self):
        return self.subject

    class Meta:
        verbose_name = "Сообщение"
        verbose_name_plural = "Сообщения"
        permissions = [
            ("can_view_all_messages", "Can view all messages"),
        ]


class Mailing(models.Model):
    STATUS_CREATED = "created"
    STATUS_RUNNING = "running"
    STATUS_FINISHED = "finished"

    STATUS_CHOICES = [
        (STATUS_CREATED, "Создана"),
        (STATUS_RUNNING, "Запущена"),
        (STATUS_FINISHED, "Завершена"),
    ]

    status = models.CharField(
        max_length=25,
        choices=STATUS_CHOICES,
        default=STATUS_CREATED,
        verbose_name="Статус",
    )
    recipients = models.ManyToManyField(Recipient, related_name="mailings", verbose_name="Получатели")
    message = models.ForeignKey(
        Message,
        on_delete=models.CASCADE,
        related_name="mailings",
        verbose_name="Сообщение",
    )
    start_time = models.DateTimeField(verbose_name="Дата и время отправки рассылки")
    end_time = models.DateTimeField(verbose_name="Дата и время окончания отправки рассылки")
    owner = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True, related_name="mailings_created")

    def update_status(self):
        now = timezone.now()

        if now < self.start_time:
            new_status = "Создана"
        elif self.start_time <= now <= self.end_time:
            new_status = "Запущена"
        elif now > self.end_time:
            new_status = "Завершена"

        if self.status != new_status:
            self.status = new_status
            self.save(update_fields=["status"])

    def __str__(self):
        return f"Рассылка номер: {self.pk} - {self.status}"

    class Meta:
        verbose_name = "Рассылка"
        verbose_name_plural = "Рассылки"
        permissions = [
            ("can_view_all_mailings", "Can view all mailings"),
            ("can_disable_mailing", "Can disable mailing"),
        ]


class MailingAttempt(models.Model):
    STATUS_SUCCESS = "success"
    STATUS_FAIL = "fail"

    STATUS_CHOICES = [
        (STATUS_SUCCESS, "Успешно"),
        (STATUS_FAIL, "Не успешно"),
    ]

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_FAIL,
        verbose_name="Статус попытки рассылки",
    )
    server_response = models.TextField(verbose_name="Ответ почтового сервера", blank=True, null=True)
    mailing = models.ForeignKey(
        Mailing,
        on_delete=models.CASCADE,
        related_name="attempts",
        verbose_name="Рассылка",
    )
    attempt_datetime = models.DateTimeField(verbose_name="Дата и время попытки рассылки")

    def __str__(self):
        return f"Попытка рассылки {self.pk} - {self.status}"

    class Meta:
        verbose_name = "Попытка рассылки"
        verbose_name_plural = "Попытки рассылки"
        ordering = ("-attempt_datetime",)
