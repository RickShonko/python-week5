# python-week5
📝 General README
# 🏗️ OOP Concepts in Python – Assignment

This repository contains two Python programs that demonstrate **Object-Oriented Programming (OOP)** concepts such as **Classes, Objects, Inheritance, Encapsulation, and Polymorphism**.

---

## 📂 Project Structure


├── class.py # Assignment 1: Smartphone and GamingPhone classes
├── polymorphism.py # Activity 2: Polymorphism Challenge with Vehicles
├── README.md # General documentation (this file)
├── README_class.md # Specific documentation for class.py
├── README_polymorphism.md # Specific documentation for polymorphism.py


---

## 📘 Concepts Covered

1. **Classes & Objects**
   - Designed a `Smartphone` class with attributes and methods.
   - Created objects (`phone1`, `gaming_phone`) from these classes.

2. **Constructors (`__init__`)**
   - Used constructors to initialize each object with unique values.

3. **Attributes & Methods**
   - Examples: `brand`, `model`, `storage`, and methods like `call()`, `charge()`.

4. **Inheritance**
   - `GamingPhone` class inherits from `Smartphone`.
   - `Car`, `Plane`, and `Boat` classes inherit from `Vehicle`.

5. **Encapsulation**
   - Each class manages its own data (battery, storage, movement type).

6. **Polymorphism**
   - Same method `move()` defined differently in `Car`, `Plane`, and `Boat`.

---

## 🌱 What I Learned

- How to design and initialize **classes and objects** in Python.
- The role of **constructors** in setting up object data.
- How to use **methods** to define object behavior.
- The importance of **inheritance** to avoid code duplication.
- How **encapsulation** hides internal details and exposes only necessary functionality.
- How **polymorphism** allows one method name (`move`) to perform different actions depending on the class.

---

## 🏗️ How to Run
Run each file using:

```bash
python class.py
python polymorphism.py

🚀 Summary

This assignment gave me hands-on experience with OOP in Python.
I learned how to design classes, create subclasses, and use inheritance and polymorphism to make my code more reusable and powerful.