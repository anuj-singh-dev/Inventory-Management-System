# Inventory management system

class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def display(self):
        print(f"Name : {self.name}")
        print(f"Price : {self.price}")
        print(f"Stock : {self.stock}")

class Inventory():
    def __init__(self):
        self.product = []

    def add_product(self, product):
        self.product.append(product)
        print("Product Added Sucessfully")

    def view_products(self):
        
        if len(self.product) == 0:
            print("No Product Found")

        else:
            for product in self.product:
                product.display()
                print("--------")

    def search_products(self, name):
        found = False

        for product in self.product:
            if product.name == name:
                print("Product Found")
                product.display()
                found = True
                break


        if not found:
            print("No product Found")

    def update_stk(self, name, quantity):
        found = False

        for product in self.product:
            if product.name == name:
                product.stock += quantity
                print(f"Product Added Successfully")
                found = True
                break

        if not found:
            print("Product Not Found")
    
    def delete_prd(self, name):
        found = False

        for product in self.product:
            if product.name == name:
                self.product.remove(product)
                print("Product Deleted Successfully")
                found = True
                break
        
        if not found:
            print("Product Not Found")



op_stk_det = Product("Ice Cream",25, 1005)
inventory = Inventory()
p1 = Product("Milk",35,108)
p2 = Product("Ice Cream",25, 1005)
# op_stk_det.display()
inventory.add_product(p1)
inventory.add_product(p2)
inventory.view_products()
inventory.search_products("Milk")
inventory.update_stk("Milk", 200)
inventory.view_products()
inventory.delete_prd("Milk")
inventory.view_products()