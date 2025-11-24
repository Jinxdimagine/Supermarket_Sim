from queue import Queue
import threading
import time

class Register(threading.Thread):
    def __init__(self, id):
        super().__init__(daemon=True)
        self.id = id
        self.queue = Queue()

    def add_customer(self, customer):
        print(f"[DEBUG] zákazník {customer.id} přidán do fronty kasy {self.id} (fronta před: {self.queue.qsize()})")
        self.queue.put(customer)

    def run(self):
        while True:
            customer = self.queue.get()  # blokuje, dokud není zákazník

            try:
                # Ošetření pokud by někdo náhodou poslal sentinel (None)
                if customer is None:
                    self.queue.task_done()
                    break

                print(f"Kasa {self.id}: zpracovávám zákazníka {customer.id}")

                # ošetření prázdného košíku
                if not getattr(customer, "cart", None):
                    print(f"Kasa {self.id}: zákazník {customer.id} nemá žádné položky.")
                    print(f"Kasa {self.id}: hotovo zákazník {customer.id}")
                    continue  # finally zajistí task_done()

                # skenování položek (doba závislá na množství)
                for item, qty in customer.cart.items():
                    # simulate scanning time per item
                    time.sleep(1.0 * qty)

                print(f"Kasa {self.id}: hotovo zákazník {customer.id}")

            except Exception as e:
                # logni chybu, aby vlákno neskončilo bez povšimnutí
                print(f"[ERROR] Kasa {self.id}: chyba při zpracování zákazníka {getattr(customer,'id', '?')}: {e}")
            finally:
                # vždy oznámíme, že úkol ve frontě byl dokončen
                try:
                    self.queue.task_done()
                except Exception:
                    pass
