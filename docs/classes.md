# Classes

## Basic Class

```python
class Person:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def greet(self) -> str:
        return f"Hello, my name is {self.name}"
```

## Inheritance

```python
class Employee(Person):
    def __init__(self, name: str, age: int, role: str):
        super().__init__(name, age)
        self.role = role

    def work(self) -> str:
        return f"{self.name} is working as {self.role}"
```

## Data Classes

```python
from dataclasses import dataclass

@dataclass
class Point:
    x: float
    y: float

    def distance(self, other: "Point") -> float:
        return ((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5
```
