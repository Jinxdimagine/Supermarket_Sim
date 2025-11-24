import random
import time
import threading
class Customer(threading.Thread):
    def __init__(self, id, inventory, registers):
        super().__init__()
        self.id = id
        self.inventory = inventory
        self.registers = registers
        self.cart = {}

    def run(self):
        print(f"Zákazník {self.id} vstoupil do obchodu")

        # nákup 3–6 druhů položek
        for product in self.inventory.items:
            if random.random() < 0.5:
                wanted = random.randint(1, 5)
                taken = self.inventory.take_item(product, wanted)
                if taken > 0:
                    self.cart[product] = taken
                time.sleep(random.uniform(1, 3))  # prochází obchodem

                print(f"Zákazník {self.id} jde k pokladně s {self.cart}")

        # vybere nejkratší frontu
        best_register = min(self.registers, key=lambda r: r.queue.qsize())
        print(f"Zákazník {self.id} vybral pokladnu {best_register.id} (dlouhá fronta: {best_register.queue.qsize()})")
        best_register.add_customer(self)



