import json
import os

from models.product import Product


DATA_FILE = "data/products.json"
products = []


def load_products():
    global products

    if not os.path.exists(DATA_FILE):
        products = []
        return

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            product_data = json.load(file)

        products = [
            Product.from_dict(item)
            for item in product_data
        ]

    except (json.JSONDecodeError, OSError, KeyError, TypeError):
        print("Ürün verileri yüklenemedi. Boş listeyle devam ediliyor.")
        products = []


def save_products():
    os.makedirs("data", exist_ok=True)

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(
            [product.to_dict() for product in products],
            file,
            ensure_ascii=False,
            indent=4
        )


def generate_product_id():
    if not products:
        return 1

    return max(product.id for product in products) + 1


def get_integer(prompt, minimum=0):
    while True:
        try:
            value = int(input(prompt))

            if value < minimum:
                print(f"Değer en az {minimum} olmalıdır.")
                continue

            return value

        except ValueError:
            print("Lütfen geçerli bir tam sayı girin.")


def get_float(prompt, minimum=0):
    while True:
        try:
            value = float(input(prompt).replace(",", "."))

            if value < minimum:
                print(f"Değer en az {minimum} olmalıdır.")
                continue

            return value

        except ValueError:
            print("Lütfen geçerli bir sayı girin.")


def find_product_by_id(product_id):
    for product in products:
        if product.id == product_id:
            return product

    return None


def add_product():
    print("\n===== Yeni Ürün Ekle =====")

    name = input("Ürün adı: ").strip()
    category = input("Kategori: ").strip()

    if not name or not category:
        print("Ürün adı ve kategori boş bırakılamaz.")
        return

    stock = get_integer("Stok miktarı: ", minimum=0)
    buy_price = get_float("Alış fiyatı: ", minimum=0)
    sell_price = get_float("Satış fiyatı: ", minimum=0)

    product = Product(
        generate_product_id(),
        name,
        category,
        stock,
        buy_price,
        sell_price
    )

    products.append(product)
    save_products()

    print("\nÜrün başarıyla eklendi.")
    print(product)


def list_products():
    print("\n===== Ürün Listesi =====")

    if not products:
        print("Henüz kayıtlı ürün bulunmuyor.")
        return

    for product in products:
        print(product)
        print("-" * 40)


def search_product():
    print("\n===== Ürün Ara =====")

    search_text = input("Ürün adı veya kategori: ").strip().lower()

    results = [
        product
        for product in products
        if search_text in product.name.lower()
        or search_text in product.category.lower()
    ]

    if not results:
        print("Aramaya uygun ürün bulunamadı.")
        return

    for product in results:
        print(product)
        print("-" * 40)


def update_product():
    print("\n===== Ürün Güncelle =====")

    product_id = get_integer("Güncellenecek ürünün ID'si: ", minimum=1)
    product = find_product_by_id(product_id)

    if product is None:
        print("Bu ID'ye sahip ürün bulunamadı.")
        return

    print("Değiştirmek istemediğiniz alanı boş bırakın.")

    name = input(f"Ürün adı [{product.name}]: ").strip()
    category = input(f"Kategori [{product.category}]: ").strip()
    stock = input(f"Stok [{product.stock}]: ").strip()
    buy_price = input(f"Alış fiyatı [{product.buy_price}]: ").strip()
    sell_price = input(f"Satış fiyatı [{product.sell_price}]: ").strip()

    if name:
        product.name = name

    if category:
        product.category = category

    try:
        if stock:
            new_stock = int(stock)

            if new_stock < 0:
                raise ValueError

            product.stock = new_stock

        if buy_price:
            new_buy_price = float(buy_price.replace(",", "."))

            if new_buy_price < 0:
                raise ValueError

            product.buy_price = new_buy_price

        if sell_price:
            new_sell_price = float(sell_price.replace(",", "."))

            if new_sell_price < 0:
                raise ValueError

            product.sell_price = new_sell_price

    except ValueError:
        print("Sayısal alanlara geçerli ve negatif olmayan değerler girilmelidir.")
        return

    save_products()
    print("Ürün başarıyla güncellendi.")


def delete_product():
    print("\n===== Ürün Sil =====")

    product_id = get_integer("Silinecek ürünün ID'si: ", minimum=1)
    product = find_product_by_id(product_id)

    if product is None:
        print("Bu ID'ye sahip ürün bulunamadı.")
        return

    confirmation = input(
        f"'{product.name}' ürününü silmek istediğinize emin misiniz? (E/H): "
    ).strip().lower()

    if confirmation != "e":
        print("Silme işlemi iptal edildi.")
        return

    products.remove(product)
    save_products()

    print("Ürün başarıyla silindi.")


def show_low_stock_products():
    print("\n===== Kritik Stok Ürünleri =====")

    limit = get_integer("Kritik stok sınırı: ", minimum=0)

    low_stock_products = [
        product
        for product in products
        if product.stock <= limit
    ]

    if not low_stock_products:
        print("Kritik stok seviyesinde ürün bulunmuyor.")
        return

    for product in low_stock_products:
        print(product)
        print("-" * 40)


def show_menu():
    print("\n===== Inventory Management System =====")
    print("1 - Ürün Ekle")
    print("2 - Ürünleri Listele")
    print("3 - Ürün Ara")
    print("4 - Ürün Güncelle")
    print("5 - Ürün Sil")
    print("6 - Kritik Stokları Göster")
    print("7 - Çıkış")


def main():
    load_products()

    while True:
        show_menu()
        choice = input("Seçiminiz: ").strip()

        if choice == "1":
            add_product()

        elif choice == "2":
            list_products()

        elif choice == "3":
            search_product()

        elif choice == "4":
            update_product()

        elif choice == "5":
            delete_product()

        elif choice == "6":
            show_low_stock_products()

        elif choice == "7":
            print("Program kapatıldı.")
            break

        else:
            print("Geçersiz seçim. Lütfen 1-7 arasında bir değer girin.")


if __name__ == "__main__":
    main()