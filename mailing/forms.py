from django.forms import BooleanField, CheckboxSelectMultiple, ModelForm
from django.forms.widgets import CheckboxSelectMultiple as CheckboxSelectMultipleWidget

from mailing.models import Mailing, Message, Recipient


class StyleFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            widget = field.widget
            if isinstance(field, BooleanField):
                widget.attrs["class"] = "form-check-input"
            elif isinstance(widget, CheckboxSelectMultipleWidget):
                pass
            else:
                widget.attrs["class"] = "form-control"
                if not field.label:
                    widget.attrs["placeholder"] = field_name.replace("_", " ").title()


class RecipientForm(StyleFormMixin, ModelForm):
    class Meta:
        model = Recipient
        fields = (
            "email",
            "full_name",
            "comment",
        )


class MessageForm(StyleFormMixin, ModelForm):
    class Meta:
        model = Message
        fields = (
            "subject",
            "body",
        )


class MailingForm(StyleFormMixin, ModelForm):
    class Meta:
        model = Mailing
        fields = (
            "start_time",
            "end_time",
            "message",
            "recipients",
        )
        widgets = {"recipients": CheckboxSelectMultiple}
