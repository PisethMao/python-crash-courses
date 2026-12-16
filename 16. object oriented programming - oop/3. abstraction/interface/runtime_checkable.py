from typing import Protocol
class Runnable(Protocol):
    def run(self) -> None:
        ...
class Task:
    def run(self) -> None:
        print("Task is running")
task = Task()
print(isinstance(task, Runnable))