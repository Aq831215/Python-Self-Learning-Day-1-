class Car():
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color
    def drive(self):
        print(f"這台{self.color}的{self.brand}正在路上跑")

car1 = Car('Toyota', '紅色')
car1.drive()

car2 = Car('Tesla', '藍色')
car2.drive()