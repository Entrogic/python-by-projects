# Modules

## Creating a Module

```python
# mymodule.py
def hello():
    return "Hello!"
```

## Importing

```python
import mymodule
mymodule.hello()
```

```python
from mymodule import hello
hello()
```

```python
from mymodule import hello as greet
greet()
```

## if __name__ == "__main__"

```python
def main():
    print("Running directly")

if __name__ == "__main__":
    main()
```
