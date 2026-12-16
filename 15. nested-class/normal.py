class Computer:
    class CPU:
        def __init__(self, brand):
            self.brand = brand
        def display(self):
            print(f"CPU Brand: {self.brand}")

cpu = Computer.CPU("Intel")
cpu.display()