from django.urls import path
from mailing.views import RecipientList, RecipientDetail, RecipientCreate, RecipientUpdate, RecipientDelete
from mailing.apps import MailingConfig

app_name = MailingConfig.name

urlpatterns = [
    # recipient
    path("recipients/", RecipientList.as_view(), name="recipient_list"),
    path("recipients/detail/", RecipientDetail.as_view(), name="recipient_detail"),
    path("recipients/<int:pk>/create/", RecipientCreate.as_view(), name="recipient_create"),
    path("recipients/<int:pk>/update/", RecipientUpdate.as_view(), name="recipient_update"),
    path("recipients/<int:pk>/delete/", RecipientDelete.as_view(), name="recipient_delete"),
]
