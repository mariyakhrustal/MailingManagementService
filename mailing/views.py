from django.conf import settings
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404, render, redirect
from django.urls import reverse_lazy
from django.utils import timezone
from django.views import View
from django.views.generic import CreateView, DeleteView, DetailView, ListView, TemplateView, UpdateView

from mailing.forms import MailingForm, MessageForm, RecipientForm
from mailing.models import Mailing, MailingAttempt, Message, Recipient


# View for mailing attempts
class MailingAttemptList(LoginRequiredMixin, ListView):
    model = MailingAttempt
    template_name = "mailing/attempt_list.html"
    context_object_name = "attempts"

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name="Managers").exists():
            return MailingAttempt.objects.all()
        return MailingAttempt.objects.filter(mailing__owner=user)


# view for home page
class Home(TemplateView):
    template_name = "mailing/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        now = timezone.now()
        # 1 Общее количество всех созданных рассылок.
        total_mailings = Mailing.objects.all().count()
        # 2 Количество активных рассылок
        active_mailings = Mailing.objects.filter(status="Запущена", start_time__lte=now, end_time__gte=now).count()
        # 3 Количество уникальных получателей (общее число клиентов в системе).
        unique_recipients = Recipient.objects.count()
        context.update(
            {
                "total_mailings": total_mailings,
                "active_mailings": active_mailings,
                "unique_recipients": unique_recipients,
            }
        )
        return context


# Views for recipients
class RecipientList(LoginRequiredMixin, ListView):
    model = Recipient
    context_object_name = "recipients"
    template_name = "mailing/recipient/recipient_list.html"

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name="Managers").exists():
            return Recipient.objects.all()
        return Recipient.objects.filter(owner=user)


class RecipientDetail(LoginRequiredMixin, DetailView):
    model = Recipient
    context_object_name = "recipient"
    template_name = "mailing/recipient/recipient_detail.html"

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name="Managers").exists():
            return Recipient.objects.all()
        return Recipient.objects.filter(owner=user)


class RecipientCreate(LoginRequiredMixin, CreateView):
    model = Recipient
    form_class = RecipientForm
    template_name = "mailing/recipient/recipient_form.html"
    success_url = reverse_lazy("mailing:recipient_list")

    def form_valid(self, form):
        recipient = form.save()
        user = self.request.user
        recipient.owner = user
        recipient.save()
        return super().form_valid(form)


class RecipientUpdate(LoginRequiredMixin, UpdateView):
    model = Recipient
    form_class = RecipientForm
    template_name = "mailing/recipient/recipient_form.html"
    success_url = reverse_lazy("mailing:recipient_list")

    def get_queryset(self):
        return Recipient.objects.filter(owner=self.request.user)


class RecipientDelete(LoginRequiredMixin, DeleteView):
    model = Recipient
    success_url = reverse_lazy("mailing:recipient_list")
    template_name = "mailing/recipient/recipient_confirm_delete.html"

    def get_queryset(self):
        return Recipient.objects.filter(owner=self.request.user)


# Views for messages
class MessageList(LoginRequiredMixin, ListView):
    model = Message
    context_object_name = "messages"
    template_name = "mailing/message/message_list.html"

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name="Managers").exists():
            return Message.objects.all()
        return Message.objects.filter(owner=user)


class MessageDetail(LoginRequiredMixin, DetailView):
    model = Message
    context_object_name = "message"
    template_name = "mailing/message/message_detail.html"

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name="Managers").exists():
            return Message.objects.all()
        return Message.objects.filter(owner=user)


class MessageCreate(LoginRequiredMixin, CreateView):
    model = Message
    form_class = MessageForm
    template_name = "mailing/message/message_form.html"
    success_url = reverse_lazy("mailing:message_list")

    def form_valid(self, form):
        message = form.save()
        user = self.request.user
        message.owner = user
        message.save()
        return super().form_valid(form)


class MessageUpdate(LoginRequiredMixin, UpdateView):
    model = Message
    form_class = MessageForm
    template_name = "mailing/message/message_form.html"
    success_url = reverse_lazy("mailing:message_list")

    def get_queryset(self):
        return Message.objects.filter(owner=self.request.user)


class MessageDelete(LoginRequiredMixin, DeleteView):
    model = Message
    success_url = reverse_lazy("mailing:message_list")
    template_name = "mailing/message/message_confirm_delete.html"

    def get_queryset(self):
        return Message.objects.filter(owner=self.request.user)


# Views for mailing
class MailingList(LoginRequiredMixin, ListView):
    model = Mailing
    context_object_name = "mailings"
    template_name = "mailing/mailing/mailing_list.html"

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name="Managers").exists():
            return Mailing.objects.all()
        return Mailing.objects.filter(owner=user)


class MailingDetail(LoginRequiredMixin, DetailView):
    model = Mailing
    context_object_name = "mailing"
    template_name = "mailing/mailing/mailing_detail.html"

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name="Managers").exists():
            return Mailing.objects.all()
        return Mailing.objects.filter(owner=user)

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        obj.update_status()  # ← пересчёт и сохранение статуса
        return obj


class MailingCreate(LoginRequiredMixin, CreateView):
    model = Mailing
    form_class = MailingForm
    template_name = "mailing/mailing/mailing_form.html"
    success_url = reverse_lazy("mailing:mailing_list")

    def form_valid(self, form):
        mailing = form.save()
        user = self.request.user
        mailing.owner = user
        mailing.save()
        return super().form_valid(form)


class MailingUpdate(LoginRequiredMixin, UpdateView):
    model = Mailing
    form_class = MailingForm
    template_name = "mailing/mailing/mailing_form.html"
    success_url = reverse_lazy("mailing:mailing_list")

    def get_queryset(self):
        return Mailing.objects.filter(owner=self.request.user)


class MailingDelete(LoginRequiredMixin, DeleteView):
    model = Mailing
    success_url = reverse_lazy("mailing:mailing_list")
    template_name = "mailing/mailing/mailing_confirm_delete.html"

    def get_queryset(self):
        return Mailing.objects.filter(owner=self.request.user)


class StartMailing(LoginRequiredMixin, View):
    """Контроллер для ручного запуска рассылки по требованию через интерфейс пользователя"""

    template_name = "mailing/mailing/mailing_detail.html"

    def post(self, request, pk):
        mailing = get_object_or_404(Mailing, pk=pk, owner=request.user)
        now = timezone.now()
        if not (mailing.start_time <= now <= mailing.end_time):
            return render(
                request,
                self.template_name,
                {
                    "mailing": mailing,
                    "error": "Сейчас отправка запрещена. Время отправки рассылки не входит в допустимое время.",
                },
            )
        recipients = mailing.recipients.all()
        success_count = 0
        fail_count = 0

        for recipient in recipients:
            try:
                send_mail(
                    subject=mailing.message.subject,
                    message=mailing.message.body,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[recipient.email],
                    fail_silently=False,
                )
                MailingAttempt.objects.create(
                    mailing=mailing,
                    status=MailingAttempt.STATUS_SUCCESS,
                    server_response="Отправлено успешно",
                    attempt_datetime=now,
                )
                success_count += 1
            except Exception as e:
                MailingAttempt.objects.create(
                    mailing=mailing,
                    status=MailingAttempt.STATUS_FAIL,
                    server_response=str(e),
                    attempt_datetime=now,
                )
                fail_count += 1

        return render(
            request,
            self.template_name,
            {"mailing": mailing, "success": f"Рассылка завершена. Успешно: {success_count}, Ошибки: {fail_count}."},
        )


class DisableMailing(LoginRequiredMixin, PermissionRequiredMixin, View):
    permission_required = "mailing.can_disable_mailing"

    def post(self, request, pk):
        mailing = get_object_or_404(Mailing, pk=pk)

        mailing.status = Mailing.STATUS_FINISHED
        mailing.end_time = timezone.now()
        mailing.save(update_fields=["status", "end_time"])

        return redirect("mailing:mailing_list")


class MailingStatistics(LoginRequiredMixin, TemplateView):
    template_name = "mailing/statistics.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user

        attempts = MailingAttempt.objects.filter(mailing__owner=user)

        context["success_count"] = attempts.filter(status="success").count()
        context["fail_count"] = attempts.filter(status="fail").count()
        context["sent_messages"] = attempts.filter(status="success").count()

        return context
