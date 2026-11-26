class Product:

    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def get_info(self):
        print(f"{self.name} Product having price {self.price} and under category is {self.category}")

    def apply_discount(self, percent):
        return self.price - (self.price * percent) / 100

    def __str__(self):
        return f"{self.name} Product price is {self.price}"

    def __add__(self, other):
        return f"Combined {self.name} and {other.name} product's price is {self.price + other.price}"

prd1 = Product("Apple", 200, "Fruit")
prd2 = Product("iPhone", 89000, "Smart Phone")
total = prd1 + prd2

print(total)
print(prd1)
print(prd2)