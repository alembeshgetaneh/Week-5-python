# 📌 OOP Assignment - Alembesh Getaneh

## 🎯 Overview
This project demonstrates **Object-Oriented Programming (OOP)** concepts in Python using personalized real-world examples.  
It includes **class creation, constructors, inheritance, polymorphism, and method overriding**.  

The main theme is inspired by my **experience in Fintech & SACCO systems** (Chromepay) where mobile/web apps are commonly used for financial services.  

---

## 🏗️ Assignment 1: Design Your Own Class
### ✅ Class: `FintechApp`
- Attributes: `name`, `users`, `version`
- Methods:
  - `info()` → returns app details
  - `transaction(amount)` → simulates a financial transaction  

### ✅ Class: `MobileApp` (inherits from `FintechApp`)
- Extra attribute: `os` (Operating System)
- Overrides the `info()` method to include OS details  

### Example Output
Chromepay Web v1.2.0 has 500 active users.
Processed a transaction of 2500 Birr.
Chromepay Mobile v2.1.5 (Android) has 1200 active users.
Processed a transaction of 5000 Birr.

yaml
Copy code

---

## 🎭 Activity 2: Polymorphism Challenge
We demonstrate polymorphism using the `move()` method across different `Vehicle` classes.  
- `Car.move()` → "Driving on the road 🚗"  
- `Plane.move()` → "Flying in the sky ✈️"  
- `Boat.move()` → "Sailing on water ⛵"  

### Example Output
Driving on the road 🚗
Flying in the sky ✈️
Sailing on water ⛵

yaml
Copy code

---

## ⚙️ How to Run
1. Install Python (>=3.8 recommended).
2. Save the script as `oop-assignment.py`.
3. Open terminal and run:
   ```bash
   python oop-assignment.py
You’ll see the output printed in the console.

🧑‍💻 Prepared by
Alembesh Getaneh

🎓 Computer Science Student (PLP, July 2025)

💼 Experience in Python, IT Support, SACCO Systems, and Web Development

📫 Email: alembeshgetaneh@gmail.com

✅ Learning Outcomes
Designed and implemented custom classes with constructors

Demonstrated inheritance and method overriding

Practiced polymorphism using a unified method (move())

Personalized the project to reflect real-world fintech applications