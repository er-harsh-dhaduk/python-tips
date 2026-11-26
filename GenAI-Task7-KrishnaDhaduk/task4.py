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

class Laptop(Product):

    def __init__(self, name, price, category, warrenty_years):
        super().__init__(name, price, category)
        self.price = price
        self.warrenty_years = warrenty_years

    def get_info(self):
        print(f"-> Laptop is {self.name}")
        print(f"-> Price is {self.price} with {self.category} brand category and {self.warrenty_years} no.of years warrenty.")

class Mobile(Product):

    def __init__(self, name, price, category, warrenty_years):
        super().__init__(name, price, category)
        self.price = price
        self.warrenty_years = warrenty_years

    def get_info(self):
        print(f"--> Mobile is {self.name}")
        print(f"--> Price is {self.price} with {self.category} brand category and {self.warrenty_years} no.of years warrenty.")

prd1 = Product("Apple", 200, "Fruit")
prd2 = ElectronicProduct("iPhone", 89000, "Smart Phone", 2)
prd3 = Laptop("Macbook Pro", 1289000, "Apple", 1)
prd4 = Laptop("Zen1", 19000, "Asus", 1)
prd5 = Laptop("Inspire 2300", 39000, "Dell", 2)

prd6 = Mobile("Iphone18 Pro Max", 129000, "Apple", 1)
prd7 = Mobile("Samsung Ultra 18", 179000, "Sansung", 2)
prd8 = Mobile("MogoG", 9000, "Motorila", 1)

for index, product in enumerate([prd1, prd2, prd3, prd4, prd5, prd6, prd7, prd8]):
    print(f"{index+1} product start here ====****====")
    product.get_info()
    print(f"{index+1} product end here ====****====")
