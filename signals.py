from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver
from .models import Account, Transaction

@receiver(pre_save, sender=Account)
def save_previous_balance(sender, instance, **kwargs):
    if instance.pk:
        old_balance = sender.objects.get(pk=instance.pk).balance
        instance._old_balance = old_balance
    else:
        instance._old_balance = instance.balance

@receiver(post_save, sender=Account)
def create_transaction_on_balance_change(sender, instance, created, **kwargs):
    if created:
        # Новый аккаунт — транзакцию не создаём
        return

    old_balance = getattr(instance, '_old_balance', instance.balance)
    change = instance.balance - old_balance

    if change == 0:
        return

    t_type = 'deposit' if change > 0 else 'withdraw'

    Transaction.objects.create(
        account=instance,
        amount=abs(change),
        type=t_type
    )
