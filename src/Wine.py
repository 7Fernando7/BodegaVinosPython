class Wine:
    def __init__(self, name, year, price, stock, country, wine_type):
        self.name = name
        self.year = year
        self.price = price
        self.stock = stock
        self.country = country
        self.wine_type = wine_type

    def has_stock(self, quantity):
        return self.stock >= quantity

    def __str__(self):
        return f"{self.name} ({self.year}) - {self.price}€"
