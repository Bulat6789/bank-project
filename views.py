from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Account, Transaction
from .serializers import AccountSerializer, TransactionSerializer
from django.http import JsonResponse
from django.shortcuts import render


# --- Просмотр всех аккаунтов и создание нового ---
class AccountListCreateView(generics.ListCreateAPIView):
    queryset = Account.objects.all()
    serializer_class = AccountSerializer


# --- Просмотр, редактирование или удаление конкретного аккаунта ---
class AccountDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Account.objects.all()
    serializer_class = AccountSerializer


# --- Пополнение счёта ---
class DepositView(APIView):
    def post(self, request, pk):
        try:
            account = Account.objects.get(pk=pk)
        except Account.DoesNotExist:
            return Response({"error": "Account not found"}, status=status.HTTP_404_NOT_FOUND)

        amount = request.data.get("amount")
        if not amount:
            return Response({"error": "Amount is required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            amount = int(amount)
        except ValueError:
            return Response({"error": "Amount must be a number"}, status=status.HTTP_400_BAD_REQUEST)

        account.balance += amount
        account.save()
        return Response({"message": f"Deposited {amount}₽ to {account.owner}"})


# --- Снятие средств ---
class WithdrawView(APIView):
    def post(self, request, pk):
        try:
            account = Account.objects.get(pk=pk)
        except Account.DoesNotExist:
            return Response({"error": "Account not found"}, status=status.HTTP_404_NOT_FOUND)

        amount = request.data.get("amount")
        if not amount:
            return Response({"error": "Amount is required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            amount = int(amount)
        except ValueError:
            return Response({"error": "Amount must be a number"}, status=status.HTTP_400_BAD_REQUEST)

        if amount > account.balance:
            return Response({"error": "Insufficient funds"}, status=status.HTTP_400_BAD_REQUEST)

        account.balance -= amount
        account.save()
        return Response({"message": f"Withdrew {amount}₽ from {account.owner}"})


# --- Просмотр всех транзакций ---
class TransactionListView(generics.ListAPIView):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer


def accounts_list(request):
    accounts = Account.objects.all().values('id', 'owner', 'balance')
    return JsonResponse(list(accounts), safe=False)


def frontend(request):
    return render(request, 'index.html')