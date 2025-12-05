from django.urls import path

from mailing.apps import MailingConfig
from mailing.views import RecipientCreate, RecipientDelete, RecipientDetail, RecipientList, RecipientUpdate

app_name = MailingConfig.name

urlpatterns = [
    # recipient
    path("recipients/", RecipientList.as_view(), name="recipient_list"),
    path("recipients/<int:pk>/", RecipientDetail.as_view(), name="recipient_detail"),
    path("recipients/create/", RecipientCreate.as_view(), name="recipient_create"),
    path("recipients/<int:pk>/update/", RecipientUpdate.as_view(), name="recipient_update"),
    path("recipients/<int:pk>/delete/", RecipientDelete.as_view(), name="recipient_delete"),
]
