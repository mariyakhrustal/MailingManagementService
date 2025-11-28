from django.contrib import admin

from mailing.models import Mailing, MailingAttempt, Message, Recipient


@admin.register(Recipient)
class RecipientAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "email",
        "full_name",
    )
    list_filter = ("email",)
    search_fields = (
        "email",
        "full_name",
        "comment",
    )


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "subject",
    )
    list_filter = ("subject",)
    search_fields = (
        "subject",
        "body",
    )


@admin.register(Mailing)
class MailingAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "status",
        "message",
        "get_recipients",
        "start_datetime",
        "end_datetime",
    )
    list_filter = (
        "status",
        "start_datetime",
        "end_datetime",
    )
    search_fields = ("message__subject",)

    def get_recipients(self, obj):
        return ", ".join([r.email for r in obj.recipients.all()])

    get_recipients.short_description = "Получатели"


@admin.register(MailingAttempt)
class MailingAttemptAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "status",
        "mailing",
        "attempt_datetime",
    )
    list_filter = (
        "status",
        "attempt_datetime",
    )
    search_fields = (
        "status",
        "server_response",
    )
