class EmailNotifier:
    def send(self, message):
        print(f"Email: {message}")
class SMSNotifier:
    def send(self, message):
        print(f"SMS: {message}")
class WrongNotifier:
    def display(self, message):
        print(message)
def notify(notifier, message):
    notifier.send(message)
notify(EmailNotifier(), "Welcome!")
notify(SMSNotifier(), "Welcome!")
notify(WrongNotifier(), "Hello")