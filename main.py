"""Simple Cashier — Minggu 09 (Database)."""

from models.digital_product import DigitalProduct
from models.food_product import FoodProduct
from models.product import Product
from models.product_catalog import ProductCatalog
from repositories.order_repository import OrderRepository
from repositories.product_repository import ProductRepository
from services.action_history import ActionHistory
from services.order_queue import OrderQueue


def judul(teks):
    print()
    print("---", teks, "---")


print("====================")
print("   SIMPLE CASHIER")
print("   Minggu 09 — Database")
print("====================")

# ------------------------------------------------------------------
# Minggu 02-03 — Class, Object, Encapsulation
# ------------------------------------------------------------------
judul("W02-03 Class, Object, Encapsulation")

contoh = Product("P000", "Contoh", 3000, 20)
print("subtotal(2)      :", contoh.subtotal(2))

try:
    contoh.price = -5000
except AttributeError:
    print("price = -5000    : ditolak (read-only property)")

try:
    contoh.change_price(-5000)
except ValueError as error:
    print("change_price(-1) :", error)

try:
    contoh.reduce_stock(999)
except ValueError as error:
    print("reduce_stock(999):", error)

# ------------------------------------------------------------------
# Minggu 04 — Inheritance & Polymorphism
# ------------------------------------------------------------------
judul("W04 Inheritance & Polymorphism")

varian = [
    Product("P001", "Indomie", 3000, 20),
    FoodProduct("F001", "Roti", 7000, 8, "2026-12-01"),
    DigitalProduct("D001", "E-Book Python", 50000, 99),
]

# Satu loop, tiga hasil berbeda, tanpa memeriksa jenis produk.
for item in varian:
    print(f"{item.code:5} {item.get_description()}")

# ------------------------------------------------------------------
# Minggu 07 & 09 — Repository & Database
# ------------------------------------------------------------------
judul("W09 Repository & Database")

product_repository = ProductRepository()
order_repository = OrderRepository()

catalog = ProductCatalog()

for product in product_repository.load():
    catalog.add(product)

print("Dimuat dari database :", len(catalog.all()), "produk")

# ------------------------------------------------------------------
# Minggu 05 — List & Dictionary
# ------------------------------------------------------------------
judul("W05 Catalog: List & Dictionary")

for item in catalog.all():
    print(f"{item.code:5} {item.name:12} {item.price:>6} stock {item.stock}")

print()
p001 = catalog.get("P001")
print("get('P001') :", p001.name if p001 else None, "(dictionary, satu langkah)")
print("get('P999') :", catalog.get("P999"), "(tidak error)")
print("search('teh') :", [p.name for p in catalog.search("teh")])
print("search('TEH') :", [p.name for p in catalog.search("TEH")])
print("search('kopi') :", catalog.search("kopi"), "(tidak ditemukan)")

# ------------------------------------------------------------------
# Minggu 06 — Stack & Queue
# ------------------------------------------------------------------
judul("W06 Queue (FIFO) vs Stack (LIFO)")

queue = OrderQueue()
history = ActionHistory()

for penanda in ["A", "B", "C"]:
    queue.enqueue(penanda)
    history.push(penanda)

print("Masuk : A B C")
print("Queue keluar :", queue.dequeue(), queue.dequeue(), queue.dequeue(), "(FIFO)")
print("Stack keluar :", history.pop(), history.pop(), history.pop(), "(LIFO)")
print("Queue kosong :", queue.dequeue(), "| Stack kosong:", history.pop())

# ------------------------------------------------------------------
# Alur penuh: Object -> Struktur Data -> Repository -> Database
# ------------------------------------------------------------------
judul("Transaksi lalu simpan ke database")

indomie = catalog.get("P001")
jumlah = 3

if indomie is None:
    print("Produk P001 tidak ditemukan di katalog.")
else:
    print("Stock Indomie sebelum :", indomie.stock)

    if indomie.stock >= jumlah:
        # Aturan bisnis tetap dijaga model, bukan oleh SQL.
        indomie.reduce_stock(jumlah)
        history.push(f"jual Indomie x{jumlah}")

        order = {
            "order_id": order_repository.next_order_id(),
            "total": indomie.price * jumlah,
            "status": "PAID",
            "items": [{"code": indomie.code, "quantity": jumlah}],
        }

        product_repository.save(catalog.all())
        order_repository.save(order)

        print("Setelah jual", jumlah, ":", indomie.stock, "-> tersimpan ke database")
    else:
        print(f"Stok Indomie tidak cukup untuk jual {jumlah} (tersisa {indomie.stock}).")

segar = ProductRepository().load()
indomie_lagi = next((p for p in segar if p.code == "P001"), None)
print("Baca ulang :", indomie_lagi.stock if indomie_lagi else "tidak ditemukan")
print("Order tersimpan :", len(OrderRepository().load()), "order")

print()
print("--- Rantai yang harus bisa dijelaskan ---")
print("Class -> Object -> Data Structure -> Repository -> Database")
