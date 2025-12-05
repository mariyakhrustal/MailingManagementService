from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from mailing.forms import RecipientForm, MessageForm
from mailing.models import Recipient, Message


# Views for recipients
class RecipientList(ListView):
    model = Recipient
    context_object_name = "recipients"
    template_name = "mailing/recipient/recipient_list.html"


class RecipientDetail(DetailView):
    model = Recipient
    context_object_name = "recipient"
    template_name = "mailing/recipient/recipient_detail.html"


class RecipientCreate(CreateView):
    model = Recipient
    form_class = RecipientForm
    template_name = "mailing/recipient/recipient_form.html"
    success_url = reverse_lazy("mailing:recipient_list")


class RecipientUpdate(UpdateView):
    model = Recipient
    form_class = RecipientForm
    template_name = "mailing/recipient/recipient_form.html"
    success_url = reverse_lazy("mailing:recipient_list")


class RecipientDelete(DeleteView):
    model = Recipient
    success_url = reverse_lazy("mailing:recipient_list")
    template_name = "mailing/recipient/recipient_confirm_delete.html"


# Views for messages
class MessageList(ListView):
    model = Message
    context_object_name = "messages"
    template_name = "mailing/message/message_list.html"


class MessageDetail(DetailView):
    model = Message
    context_object_name = "message"
    template_name = "mailing/message/message_detail.html"


class MessageCreate(CreateView):
    model = Message
    form_class = MessageForm
    template_name = "mailing/message/message_form.html"
    success_url = reverse_lazy("mailing:message_list")


class MessageUpdate(UpdateView):
    model = Message
    form_class = MessageForm
    template_name = "mailing/message/message_form.html"
    success_url = reverse_lazy("mailing:message_list")


class MessageDelete(DeleteView):
    model = Message
    success_url = reverse_lazy("mailing:message_list")
    template_name = "mailing/message/message_confirm_delete.html"
