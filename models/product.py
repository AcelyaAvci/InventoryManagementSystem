class Product:
    def __init__(self, product_id, name, category, stock, buy_price, sell_price):
        self.id = product_id
        self.name = name
        self.category = category
        self.stock = stock
        self.buy_price = buy_price
        self.sell_price = sell_price

    def calculate_profit(self):
        return self.sell_price - self.buy_price

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "stock": self.stock,
            "buy_price": self.buy_price,
            "sell_price": self.sell_price
        }

    @classmethod
    def from_dict(cls, product_data):
        return cls(
            product_data["id"],
            product_data["name"],
            product_data["category"],
            product_data["stock"],
            product_data["buy_price"],
            product_data["sell_price"]
        )

    def __str__(self):
        return (
            f"ID: {self.id}\n"
            f"Ürün Adı: {self.name}\n"
            f"Kategori: {self.category}\n"
            f"Stok: {self.stock}\n"
            f"Alış Fiyatı: {self.buy_price:.2f} TL\n"
            f"Satış Fiyatı: {self.sell_price:.2f} TL\n"
            f"Birim Kâr: {self.calculate_profit():.2f} TL"
        )