
from django.contrib import admin # type: ignore
from django.urls import path # type: ignore
from .  import views

urlpatterns = [
    path('transactions/',views.TransactionListeCreateView.as_view()),
    path('transactions/<uuid:id>/',views.TransactionRetrieveUpdateDesyroyView.as_view())

]