from django import forms
from django.forms.widgets import CheckboxSelectMultiple as CheckboxSelectMultipleWidget
from django.utils import timezone

from mailing.models import Mailing, Message, Recipient


class StyleFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            widget = field.widget
            if isinstance(field, forms.BooleanField):
                widget.attrs["class"] = "form-check-input"
            elif isinstance(widget, CheckboxSelectMultipleWidget):
                pass
            else:
                widget.attrs["class"] = "form-control"
                if not field.label:
                    widget.attrs["placeholder"] = field_name.replace("_", " ").title()


class RecipientForm(StyleFormMixin, forms.ModelForm):
    class Meta:
        model = Recipient
        fields = (
            "email",
            "full_name",
            "comment",
        )
        exclude = ("owner",)


class MessageForm(StyleFormMixin, forms.ModelForm):
    class Meta:
        model = Message
        fields = (
            "subject",
            "body",
        )
        exclude = ("owner",)


class MailingForm(StyleFormMixin, forms.ModelForm):
    class Meta:
        model = Mailing
        fields = (
            "start_time",
            "end_time",
            "message",
            "recipients",
        )
        exclude = ("owner",)
        widgets = {"recipients": forms.CheckboxSelectMultiple}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        date_fields = ["start_time", "end_time"]
        for field in date_fields:
            self.fields[field].input_formats = [
                "%d.%m.%Y %H:%M",
                "%Y-%m-%d %H:%M",
                "%Y-%m-%dT%H:%M",
            ]
            self.fields[field].widget.attrs["placeholder"] = "ДД.ММ.ГГГГ ЧЧ:ММ"
            self.fields[field].help_text = "Введите дату в формате ДД.ММ.ГГГГ ЧЧ:ММ"

    def clean(self):
        cleaned_data = super().clean()
        start = cleaned_data.get("start_time")
        end = cleaned_data.get("end_time")
        if not start or not end:
            return cleaned_data
        now = timezone.now()
        if start < now:
            self.add_error("start_time", "Дата начала рассылки не может быть в прошлом")
        if start >= end:
            self.add_error("end_time", "Окончание рассылки должно быть позже начала")
        return cleaned_data
