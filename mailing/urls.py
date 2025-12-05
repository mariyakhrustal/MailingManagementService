from django.urls import path

from mailing.apps import MailingConfig
from mailing import views

app_name = MailingConfig.name

urlpatterns = [
    # recipient
    path("recipients/", views.RecipientList.as_view(), name="recipient_list"),
    path("recipients/<int:pk>/", views.RecipientDetail.as_view(), name="recipient_detail"),
    path("recipients/create/", views.RecipientCreate.as_view(), name="recipient_create"),
    path("recipients/<int:pk>/update/", views.RecipientUpdate.as_view(), name="recipient_update"),
    path("recipients/<int:pk>/delete/", views.RecipientDelete.as_view(), name="recipient_delete"),
    # message
    path("messages/", views.RecipientList.as_view(), name="message_list"),
    path("messages/<int:pk>/", views.RecipientDetail.as_view(), name="message_detail"),
    path("messages/create/", views.RecipientCreate.as_view(), name="message_create"),
    path("messages/<int:pk>/update/", views.RecipientUpdate.as_view(), name="message_update"),
    path("messages/<int:pk>/delete/", views.RecipientDelete.as_view(), name="message_delete"),
]
