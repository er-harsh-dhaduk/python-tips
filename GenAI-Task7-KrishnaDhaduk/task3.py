class Product:

    def __init__(self, name, price, category):
        self.name = name
        self.__price = price
        self.category = category

    def get_info(self):
        print(f"{self.name} Product having price {self.__price} and under category is {self.category}")

    def get_price(self):
        print(f"Price is {self.__price}")

    def set_price(self, new_price):
        if new_price > 0:
            self.__price = new_price

    def apply_discount(self, percent):
        return self.__price - (self.__price * percent) / 100

class ElectronicProduct(Product):

    def __init__(self, name, price, category, warrenty_years):
        super().__init__(name, price, category)
        self.price = price
        self.warrenty_years = warrenty_years

    def get_info(self):
        print(f"{self.name} Product having price {self.price}, under category is {self.category} and no.of year warrenty is {self.warrenty_years}")

prd1 = Product("Apple", 200, "Fruit")
prd2 = ElectronicProduct("iPhone", 89000, "Smart Phone", 2)

prd1.get_info()
print("Before price set")
print(f"after discount price is {prd1.apply_discount(10)}")
print("After price set")
prd1.set_price(280)
print(f"after discount price is {prd1.apply_discount(10)}")


prd2.get_info()
print("Before price set")
print(f"after discount price is {prd2.apply_discount(15)}")
print("After price set")
prd2.set_price(90000)
print(f"after discount price is {prd2.apply_discount(20)}")