import time
import threading
from django.db import transaction, connection
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import DemoModel, SignalLog

@receiver(post_save, sender=DemoModel)
def demo_signal(sender, instance, created, **kwargs):
    print("\nSignal receiver started")
    print("Receiver Thread ID:", threading.get_ident())
    print(
        "Receiver inside transaction:",
        connection.in_atomic_block
    )
    with transaction.atomic():
        print("Signal transaction block started")
        print(
            "Inside signal atomic block:",
            connection.in_atomic_block
        )
        time.sleep(2)
        SignalLog.objects.create(
            message="Signal executed successfully"
        )
        print("SignalLog created")
    print("Signal transaction block completed")
    print("Signal receiver completed")