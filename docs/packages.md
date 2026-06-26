# Packages

## Package Structure

```
mypackage/
├── __init__.py
├── module_a.py
└── module_b.py
```

## __init__.py

```python
# __init__.py
from .module_a import func_a
from .module_b import func_b
```

## Usage

```python
from mypackage import func_a, func_b
```
