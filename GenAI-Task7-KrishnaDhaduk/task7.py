class Product:

    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def __add__(self, other):
        return self.price + other.price

    def __str__(self):
        return f"Product {self.name}"


class Inventory:

    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def remove_product(self, product):
        self.products.pop(product)

    def show_all_products(self):
        for prd in self.products:
            print(f"{prd.name} and price is {prd.price} and category is {prd.category}")


class Store(Inventory):

    def __init__(self, name):
        super().__init__()
        self.store_name = name

    def add_new_product(self, name, price, category):
        self.add_product(Product(name, price, category))

    def show_summary(self):
        total_items, total = 0, 0
        for prd in self.products:
            total += prd.price
            total_items += 1
        print(f"Total item is {total_items} and total value is {total}")

    def combine_products(self):
        if len(self.products) > 2:
            prd = self.products[0] + self.products[1]
            print(f"Combined both product {self.products[0].name} ${self.products[0].price} & {self.products[1].name} ${self.products[1].price} is ${prd}")
        else:
            print("Please add more then 2 products to combine products price.")

str1 = Store("Shop1")

str1.add_new_product("Apple",20,"Fruit")
str1.add_new_product("Banana",40,"Fruit")
str1.add_new_product("Apple Thick Sake",100,"Shake")
str1.show_summary()
print(str1.store_name)
str1.show_all_products()
str1.combine_products()