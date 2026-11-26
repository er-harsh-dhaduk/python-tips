class Product:

    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def get_info(self):
        print(f"{self.name} Product having price {self.price} and under category is {self.category}")

    def apply_discount(self, percent):
        return self.price - (self.price * percent) / 100


prd1 = Product("Apple", 200, "Fruit")
prd2 = Product("iPhone", 89000, "Smart Phone")

prd1.get_info()
print(f"after discount price is {prd1.apply_discount(10)}")

prd2.get_info()
print(f"after discount price is {prd2.apply_discount(15)}")
