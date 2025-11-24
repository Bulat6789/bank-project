from django.urls import path
from .views import frontend, AccountListCreateView, DepositView, WithdrawView, TransactionListView

urlpatterns = [
    path('', frontend),  # главная страница
    path('accounts/', AccountListCreateView.as_view()),  # ← .as_view() для классов
    path('accounts/<int:pk>/deposit/', DepositView.as_view()),
    path('accounts/<int:pk>/withdraw/', WithdrawView.as_view()),
    path('transactions/', TransactionListView.as_view()),
]