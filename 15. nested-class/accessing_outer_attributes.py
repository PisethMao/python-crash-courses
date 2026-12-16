class Outer:
    message = "Hello from Outer class!"
    class Inner:
        def display_message(self):
            print(Outer.message)

obj = Outer.Inner()
obj.display_message()