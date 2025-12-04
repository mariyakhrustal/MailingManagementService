from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from mailing.forms import RecipientForm
from mailing.models import Recipient


class RecipientList(ListView):
    model = Recipient
    context_object_name = "recipients"


class RecipientCreate(CreateView):
    model = Recipient
    form_class = RecipientForm
    success_url = reverse_lazy("mailing:recipient_list")


class RecipientUpdate(UpdateView):
    model = Recipient
    form_class = RecipientForm
    success_url = reverse_lazy("mailing:recipient_list")


class RecipientDelete(DeleteView):
    model = Recipient
    success_url = reverse_lazy("mailing:recipient_list")
