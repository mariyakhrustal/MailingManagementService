from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from mailing.models import Recipient
from mailing.forms import RecipientForm


class RecipientList(ListView):
    model = Recipient
    context_object_name = "recipients"


class RecipientDetail(DetailView):
    model = Recipient
    context_object_name = "recipient"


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

