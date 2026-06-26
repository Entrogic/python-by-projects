# Python vs JavaScript

## Variables

```python
# Python
name = "Alice"
age = 30
is_active = True
```

```javascript
// JavaScript
let name = "Alice";
const age = 30;
let isActive = true;
```

## Functions

```python
def greet(name: str) -> str:
    return f"Hello, {name}!"
```

```javascript
function greet(name) {
    return `Hello, ${name}!`;
}
```

## Lists / Arrays

```python
fruits = ["apple", "banana", "cherry"]
fruits.append("date")
```

```javascript
const fruits = ["apple", "banana", "cherry"];
fruits.push("date");
```

## Dictionaries / Objects

```python
person = {"name": "Alice", "age": 30}
person["age"]
```

```javascript
const person = { name: "Alice", age: 30 };
person.age;
```

## List Comprehension / Map

```python
squares = [x**2 for x in range(10)]
```

```javascript
const squares = Array.from({length: 10}, (_, i) => i ** 2);
```
