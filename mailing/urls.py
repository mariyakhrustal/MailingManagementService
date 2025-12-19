from django.urls import path
from django.views.decorators.cache import cache_page

from mailing import views
from mailing.apps import MailingConfig

app_name = MailingConfig.name

urlpatterns = [
    # home page
    path("", cache_page(60 * 10)(views.Home.as_view()), name="home"),
    # recipient
    path("recipients/", views.RecipientList.as_view(), name="recipient_list"),
    path("recipients/<int:pk>/", views.RecipientDetail.as_view(), name="recipient_detail"),
    path("recipients/create/", views.RecipientCreate.as_view(), name="recipient_create"),
    path("recipients/<int:pk>/update/", views.RecipientUpdate.as_view(), name="recipient_update"),
    path("recipients/<int:pk>/delete/", views.RecipientDelete.as_view(), name="recipient_delete"),
    # message
    path("messages/", views.MessageList.as_view(), name="message_list"),
    path("messages/<int:pk>/", views.MessageDetail.as_view(), name="message_detail"),
    path("messages/create/", views.MessageCreate.as_view(), name="message_create"),
    path("messages/<int:pk>/update/", views.MessageUpdate.as_view(), name="message_update"),
    path("messages/<int:pk>/delete/", views.MessageDelete.as_view(), name="message_delete"),
    # mailing
    path("mailings/", views.MailingList.as_view(), name="mailing_list"),
    path("mailings/<int:pk>/", views.MailingDetail.as_view(), name="mailing_detail"),
    path("mailings/create/", views.MailingCreate.as_view(), name="mailing_create"),
    path("mailings/<int:pk>/update/", views.MailingUpdate.as_view(), name="mailing_update"),
    path("mailings/<int:pk>/delete/", views.MailingDelete.as_view(), name="mailing_delete"),
    path("mailings/<int:pk>/start/", views.StartMailing.as_view(), name="mailing_start"),
    path("mailings/<int:pk>/disable/", views.DisableMailing.as_view(), name="mailing_disable"),
    path("statistics/", cache_page(60 * 10)(views.MailingStatistics.as_view()), name="mailing_statistics"),
    # mailing attempt
    path("mailings/attempts/", cache_page(60 * 10)(views.MailingAttemptList.as_view()), name="attempt_list"),
]
