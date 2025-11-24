import time
import threading

class Restocker(threading.Thread):
    def __init__(self, inventory):
        super().__init__(daemon=True)
        self.inventory = inventory

    def run(self):
        while True:
            # čeká na úkol — když není zboží, probudí se
            item = self.inventory.restock_requests.get()

            print(f"[RESTOCK] Doplňuji {item}...")
            time.sleep(2)  # simulace doby doplňování

            self.inventory.add_item(item, 20)
            print(f"[RESTOCK] {item} doplněno na {self.inventory.items[item]} kusů.")

            self.inventory.restock_requests.task_done()
