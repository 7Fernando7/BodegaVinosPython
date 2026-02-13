class Wine:

    def __init__(self, name, year, price, stock, country, wine_type):
        self.name = name
        self.year = year
        self.price = price
        self.stock = stock
        self.country = country
        self.wine_type = wine_type

    def has_stock(self, quantity: int) -> bool:
        return self.stock >= quantity

    def sell(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("Cantidad inválida")

        if not self.has_stock(quantity):
            raise ValueError("Stock insuficiente")

        self.stock -= quantity

    def __str__(self):
        return f"{self.name} ({self.year}) - {self.price}€ - Stock: {self.stock}"
