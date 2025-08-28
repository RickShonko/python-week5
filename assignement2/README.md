
```markdown
# 🎭 Polymorphism Challenge – Vehicles in Python

This project explores **Polymorphism** in Python using a `Vehicle` base class and its subclasses (`Car`, `Plane`, `Boat`).  
Each subclass defines the same method `move()` but behaves differently.

---

## 🔑 Features
- **Vehicle Base Class**
  - Method: `move()` → Generic movement message
- **Car Subclass**
  - Overrides `move()` → Prints `"Driving 🚗"`
- **Plane Subclass**
  - Overrides `move()` → Prints `"Flying ✈️"`
- **Boat Subclass**
  - Overrides `move()` → Prints `"Sailing 🚤"`

---

## 🚀 Example Usage

```python
from vehicles import Car, Plane, Boat

vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
