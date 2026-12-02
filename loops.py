
# ============================================================
# SECTION 1: BASIC FOR LOOP
# ============================================================

# 1. Print the numbers from 1 to 20.
print("\nQ1. Numbers from 1 to 20")
for i in range(1, 21):
    print(i)


# 2. Print the numbers from 20 down to 1.
print("\nQ2. Numbers from 20 down to 1")
for i in range(20, 0, -1):
    print(i)


# 3. Print all even numbers between 1 and 50.
print("\nQ3. Even numbers from 1 to 50")
for i in range(2, 51, 2):
    print(i)


# 4. Print all odd numbers between 1 and 30.
print("\nQ4. Odd numbers from 1 to 30")
for i in range(1, 30, 2):
    print(i)


# 5. Print each name on a separate line.
print("\nQ5. Print names")
names = ["Asha", "Ravi", "Meena", "Kiran"]
for name in names:
    print(name)


# ============================================================
# SECTION 2: RANGE() AND CALCULATIONS
# ============================================================

# 6. Print the numbers from 5 to 15.
print("\nQ6. Numbers from 5 to 15")
for i in range(5, 16):
    print(i)


# 7. Print multiples of 3 from 3 to 30.
print("\nQ7. Multiples of 3 from 3 to 30")
for i in range(3, 31, 3):
    print(i)


# 8. Ask the user for a number and print its multiplication table.
print("\nQ8. Multiplication table")
num = int(input("Enter a number for its multiplication table: "))
for i in range(1, 11):
    print(num, "x", i, "=", num * i)


# 9. Find the sum of numbers from 1 to 100.
print("\nQ9. Sum of numbers from 1 to 100")
total = 0
for i in range(1, 101):
    total = total + i
print("Sum:", total)


# 10. Count the vowels in a word entered by the user.
print("\nQ10. Count vowels")
word = input("Enter a word: ")
vowel_count = 0
vowels = "aeiouAEIOU"

for char in word:
    if char in vowels:
        vowel_count = vowel_count + 1

print("Number of vowels:", vowel_count)


# ============================================================
# SECTION 3: WHILE LOOP
# ============================================================

# 11. Print the numbers from 1 to 10 using a while loop.
print("\nQ11. Numbers from 1 to 10 using while")
i = 1
while i <= 10:
    print(i)
    i = i + 1


# 12. Print a countdown from 10 to 1, then print "Time's up!".
print("\nQ12. Countdown")
i = 10
while i >= 1:
    print(i)
    i = i - 1
print("Time's up!")


# 13. Keep asking for numbers until the user enters 0.
print("\nQ13. Keep entering numbers until 0")
while True:
    num = int(input("Enter a number (0 to stop): "))
    if num == 0:
        print("Program stopped")
        break


# 14. Keep asking for a password until it is correct.
print("\nQ14. Password check")
while True:
    password = input("Enter password: ")
    if password == "python123":
        break

print("Login successful!")


# ============================================================
# SECTION 4: BREAK, CONTINUE, AND PASS
# ============================================================

# 15. Print numbers from 1 to 10, but stop before 7.
print("\nQ15. Use break")
for i in range(1, 11):
    if i == 7:
        break
    print(i)


# 16. Print numbers from 1 to 10, but skip 5.
print("\nQ16. Use continue")
for i in range(1, 11):
    if i == 5:
        continue
    print(i)


# 17. Use pass as a placeholder, then print "Program completed".
print("\nQ17. Use pass")
for i in range(1, 11):
    pass

print("Program completed")


# ============================================================
# SECTION 5: NESTED LOOPS
# ============================================================

# 18. Display 3 rows, with 4 numbers in each row.
print("\nQ18. Three rows with four numbers each")
for i in range(1, 4):
    print(f"Row {i}:", end=" ")
    for j in range(1, 5):
        print(j, end=" ")
    print()


# 19. Print a triangle pattern of stars.
print("\nQ19. Star pattern")
for i in range(1, 4):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()


# 20. Print a triangle pattern of numbers.
print("\nQ20. Number pattern")
for i in range(1, 5):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()


# ============================================================
# END OF ASSIGNMENT
# ============================================================
