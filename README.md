# Password Strength Checker – Program Explanation

## 1. Import the string module

```python
import string
```

This line imports Python's built-in **string** module, which provides useful constants such as `string.punctuation` that contains all common special characters.

---

## 2. Get the password from the user

```python
password = input("Enter your password: ")
```

The program asks the user to enter a password and stores it in the variable `password`.

---

## 3. Initialize the score

```python
score = 0
```

A variable called `score` is created and initialized to **0**. It is used to count how many security requirements the password satisfies.

---

## 4. Check the password length

```python
if len(password) >= 8:
    score += 1
```

The program checks whether the password contains at least **8 characters**. If it does, one point is added to the score.

---

## 5. Check for uppercase letters

```python
if any(char.isupper() for char in password):
    score += 1
```

The `any()` function checks whether the password contains at least one uppercase letter (A–Z). If found, the score increases by one.

---

## 6. Check for lowercase letters

```python
if any(char.islower() for char in password):
    score += 1
```

This checks if the password contains at least one lowercase letter (a–z). If true, one point is added.

---

## 7. Check for digits

```python
if any(char.isdigit() for char in password):
    score += 1
```

The program checks if the password contains at least one number (0–9). If it does, the score increases by one.

---

## 8. Check for special characters

```python
special_chars = string.punctuation

if any(char in special_chars for char in password):
    score += 1
```

First, the program stores all special characters (such as `! @ # $ % ^ & *`) in the variable `special_chars`.

Then, it checks if the password contains at least one of these characters. If yes, one point is added.

---

## 9. Display the password strength

```python
if score == 5:
    print("Password Strength: Strong")
elif score >= 3:
    print("Password Strength: Medium")
else:
    print("Password Strength: Weak")
```

Finally, the program evaluates the total score:

* **Strong**: The password meets all five requirements.
* **Medium**: The password meets three or four requirements.
* **Weak**: The password meets fewer than three requirements.

---

# Example

### Input

```text
Enter your password: MyPass123!
```

### Evaluation

* Length ≥ 8 ✔
* Uppercase letter ✔
* Lowercase letter ✔
* Number ✔
* Special character ✔

### Output

```text
Password Strength: Strong
```

# Conclusion

This program evaluates the strength of a password by checking five important security criteria:

1. Minimum length (8 characters)
2. Uppercase letters
3. Lowercase letters
4. Numbers
5. Special characters

Based on the number of conditions satisfied, it classifies the password as **Weak**, **Medium**, or **Strong**. This helps users create more secure passwords and understand the basics of password security.
