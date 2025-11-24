import threading
from queue import Queue

class Inventory:
    def __init__(self):
        self.lock = threading.Lock()
        self.items = {}                  # zásoby zboží
        self.restock_requests = Queue()  # fronta požadavků na doplnění

    def add_item(self, name, quantity):
        with self.lock:
            self.items[name] = self.items.get(name, 0) + quantity

    def take_item(self, name, quantity):
        with self.lock:
            current = self.items.get(name, 0)

            # kolik si zákazník skutečně vezme
            taken = min(quantity, current)
            self.items[name] = current - taken

            # tady je ta podmínka: RESTOCK pouze když dojde na 0
            if self.items[name] == 0:
                print(f"[INVENTORY] '{name}' DOŠLO → žádam RESTOCK")
                self.restock_requests.put(name)

            return taken
