# Functions

## Basic Syntax

```python
def greet(name: str) -> str:
    return f"Hello, {name}!"
```

## Default Arguments

```python
def greet(name: str = "World") -> str:
    return f"Hello, {name}!"
```

## Multiple Returns

```python
def get_user() -> tuple[str, int]:
    return ("Alice", 30)
```

## *args and **kwargs

```python
def log(*args, **kwargs):
    for arg in args:
        print(arg)
    for key, value in kwargs.items():
        print(f"{key}: {value}")
```

## Lambda

```python
square = lambda x: x ** 2
```
