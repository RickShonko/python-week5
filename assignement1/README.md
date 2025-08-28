# 📱 Smartphone Class – OOP in Python

This project demonstrates **Object-Oriented Programming (OOP)** concepts in Python by designing a `Smartphone` class and extending it with a `GamingPhone` subclass.

---

## 🔑 Features
- **Smartphone Class**
  - Attributes: `brand`, `model`, `storage`, `battery`
  - Methods:
    - `call(number)` → Simulates calling a phone number
    - `charge()` → Restores battery to 100%
    - `use_storage(size)` → Uses available storage

- **GamingPhone Subclass**
  - Inherits from `Smartphone`
  - Adds `gpu` attribute
  - Extra method: `play_game(game)` → Plays a game but consumes battery

---

## 🚀 Example Usage

```python
from smartphone import Smartphone, GamingPhone

# Create a regular smartphone
phone1 = Smartphone("Samsung", "S23", 128)
phone1.call("0712345678")
phone1.use_storage(10)

# Create a gaming phone
gaming_phone = GamingPhone("Asus", "ROG Phone 6", 256, "Adreno 730")
gaming_phone.play_game("Call of Duty Mobile")
gaming_phone.charge()
