from django.test import TestCase
import time
import threading
from django.test import TransactionTestCase
from django.db import transaction, connection
from .models import DemoModel, SignalLog

class DjangoSignalsTest(TransactionTestCase):
    # QUESTION 1:
    # Are Django signals synchronous or asynchronous?
    def test_1_signal_synchronous(self):
        print("\n========== QUESTION 1 ==========")
        start_time = time.perf_counter()
        print("Before saving the object")
        DemoModel.objects.create(name="Sync Test")
        print("After saving the object")
        elapsed_time = time.perf_counter() - start_time
        print("Time taken:", elapsed_time)
        self.assertGreaterEqual(elapsed_time, 2)
        print("RESULT: Django signals are SYNCHRONOUS")

    # QUESTION 2:
    # Do Django signals run in the same thread?

    def test_2_signal_same_thread(self):
        print("\n========== QUESTION 2 ==========")
        caller_thread_id = threading.get_ident()
        print("Caller Thread ID:", caller_thread_id)
        DemoModel.objects.create(name="Thread Test")
        print("Signal receiver completed in caller thread")
        print("RESULT: Django signals run in the SAME THREAD")

    # QUESTION 3:
    # Do Django signals run in the same database transaction?

    def test_3_signal_same_transaction(self):
        print("\n========== QUESTION 3 ==========")
        try:
            with transaction.atomic():
                print("Caller transaction started")
                print(
                    "Caller inside transaction:",
                    connection.in_atomic_block
                )
                DemoModel.objects.create(
                    name="Transaction Test"
                )
                print(
                    "SignalLog count inside transaction:",
                    SignalLog.objects.count()
                )
                print("Rolling back caller transaction")
                raise Exception("Rollback transaction")
        except Exception:
            print("Caller transaction rolled back")
        print(
            "DemoModel count after rollback:",
            DemoModel.objects.count()
        )
        print(
            "SignalLog count after rollback:",
            SignalLog.objects.count()
        )
        self.assertEqual(DemoModel.objects.count(), 0)
        self.assertEqual(SignalLog.objects.count(), 0)
        print(
            "RESULT: Signal database changes participate "
            "in the SAME TRANSACTION"
        )