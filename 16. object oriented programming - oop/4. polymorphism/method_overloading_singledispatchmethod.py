from functools import singledispatchmethod

class Printer:
    @singledispatchmethod
    def display(self, value):
        print(f"Default: {value}")

    @display.register
    def _(self, value: int):
        print(f"Integer: {value}")

    @display.register
    def _(self, value: str):
        print(f"String: {value}")

printer = Printer()
printer.display(42)
printer.display("Hello, World!")
printer.display(3.14)