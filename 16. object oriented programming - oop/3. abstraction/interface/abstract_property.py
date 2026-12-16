from abc import ABC, abstractmethod
class Employee(ABC):
    @property
    @abstractmethod
    def salary(self) -> float:
        pass
class Developer(Employee):
    @property
    def salary(self) -> float:
        return 1000.0
dev = Developer()
print(dev.salary)