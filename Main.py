from Inventory import Inventory
from Restocker import Restocker
from Register import Register
from Customer import Customer
import time

if __name__ == "__main__":
    inventory = Inventory()
    inventory.add_item("milk", 10)
    inventory.add_item("bread", 10)
    inventory.add_item("cheese", 10)
    inventory.add_item("eggs", 10)
    inventory.add_item("coffee", 10)

    # spustit restockera (daemon - nebude blokovat ukončení programu)
    restocker = Restocker(inventory)
    restocker.start()

    # pokladny - spusť nejdřív
    registers = [Register(i) for i in range(3)]
    for r in registers:
        r.start()

    # zákazníci
    customers = [Customer(i, inventory, registers) for i in range(10)]
    for c in customers:
        c.start()

    # 1) počkej, až všichni zákazníci dokončí nákup a odeslání na pokladnu
    for c in customers:
        c.join()
    print("[MAIN] všichni zákazníci dokončili nákup a byli poslání do front")

    # 2) počkej, až pokladny vyprázdní své fronty (čeká na task_done() volání v register.run)
    for r in registers:
        print(f"[MAIN] čekám na vyprázdnění fronty kasy {r.id}")
        r.queue.join()
        print(f"[MAIN] fronta kasy {r.id} prázdná")

    print("[MAIN] VŠICHNI zákazníci byli zpracováni na pokladnách. Program končí.")
    print(inventory.items)