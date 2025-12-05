from django.forms import ModelForm, BooleanField

from mailing.models import Recipient, Message


class StyleFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field, BooleanField):
                field.widget.attrs["class"] = "form-check-input"
            else:
                field.widget.attrs["class"] = "form-control"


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
        fields = ("subject", "body",)
