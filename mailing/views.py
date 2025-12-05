from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from mailing.forms import RecipientForm
from mailing.models import Recipient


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
