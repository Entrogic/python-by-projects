# Debugging

## Print Debugging

```python
print(f"Variable x = {x}")
```

## Python Debugger (pdb)

```python
import pdb; pdb.set_trace()
```

### Commands

| Command | Description |
|---|---|
| `n` | Next line |
| `s` | Step into function |
| `c` | Continue execution |
| `p var` | Print variable |
| `l` | List source code |
| `q` | Quit debugger |

## breakpoint()

Python 3.7+ has the built-in `breakpoint()` function:

```python
breakpoint()
```

## VS Code Debugger

Set breakpoints by clicking the gutter in VS Code and pressing F5.
