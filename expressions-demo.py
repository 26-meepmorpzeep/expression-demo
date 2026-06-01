# ============================================
# Program: Personalized Expressions Demo
# Author: Al Vincent B. Bisoña
# Topic: Expressions (arithmetic, relational, input)
# ============================================

# -------------------------------
# Example 1: Arithmetic Expression
# -------------------------------
# Motorcycle fuel calculation
fuel_capacity = 5  # liters
fuel_used = 2
remaining_fuel = fuel_capacity - fuel_used
print("Example 1: Remaining fuel =", remaining_fuel, "liters")

# -------------------------------
# Example 2: Combined Expression
# -------------------------------
# Gaming score calculation
kills = 12
assists = 5
deaths = 3
score = (kills * 2) + assists - deaths
print("Example 2: Valorant score =", score)

# -------------------------------
# Example 3: Relational Expression
# -------------------------------
# Basketball points check
points = 25
print("Example 3: Did you score more than 20?", points > 20)

# -------------------------------
# Example 4: Logical Expression
# -------------------------------
# Cooking ingredient check
eggs = 2
milk = 1
print("Example 4: Enough for an omelet?", eggs >= 2 and milk >= 1)

# -------------------------------
# Example 5: Input-based Expression
# -------------------------------
# Music mood rating
try:
    mood = int(input("\nExample 5: Rate your mood (1-10): "))
    print("Mood squared =", mood ** 2)  # arithmetic with input
    print("Is mood above 7?", mood > 7) # relational with input
except ValueError:
    print("Invalid input! Please enter a number only.")

# ============================================
# End of Program
# ============================================
