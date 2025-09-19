# 1. VARIABLES
# ==============================

# 1.1 Create a variable named pi
pi = 22/7
print("Value of pi:", pi)
print("Datatype of pi:", type(pi))

# 1.2 Reserved keyword "for"
# for = 4  # ❌ This gives SyntaxError
for_value = 4
print("Value stored in for_value:", for_value)

# 1.3 Simple Interest
P = 1000   # principal
R = 5      # rate of interest
T = 3      # time in years
SI = (P * R * T) / 100
print("Simple Interest =", SI)

# ==============================
# 2. NUMBERS
# ==============================

# 2.1 format function
formatted = format(145, 'o')  # 'o' = octal representation
print("Formatted (Octal) =", formatted)

# 2.2 Pond Area + Water
r = 84
pi_val = 3.14
area = pi_val * (r**2)
water = int(area * 1.4)  # liters
print("Pond Area =", int(area))
print("Total Water (liters) =", water)

# 2.3 Speed calculation
distance = 490
time_min = 7
time_sec = time_min * 60
speed = int(distance / time_sec)
print("Speed (m/s) =", speed)

# ==============================
# 3. LIST
# ==============================

justice_league = ["Superman", "Batman", "Wonder Woman", "Flash", "Aquaman", "Green Lantern"]
print("Original List:", justice_league)

# 3.1 Number of members
print("Number of Members:", len(justice_league))

# 3.2 Add Batgirl and Nightwing
justice_league.append("Batgirl")
justice_league.append("Nightwing")
print("After Adding Members:", justice_league)

# 3.3 Move Wonder Woman to start
justice_league.remove("Wonder Woman")
justice_league.insert(0, "Wonder Woman")
print("Wonder Woman Leader:", justice_league)

# 3.4 Separate Aquaman and Flash
index_aqua = justice_league.index("Aquaman")
justice_league.insert(index_aqua + 1, "Superman")
print("After Separation:", justice_league)

# 3.5 Replace list
justice_league = ["Cyborg", "Shazam", "Hawkgirl", "Martian Manhunter", "Green Arrow"]
print("New Team:", justice_league)

# 3.6 Sort alphabetically
justice_league.sort()
print("Sorted Team:", justice_league)
print("New Leader:", justice_league[0])

# ==============================
# 4. IF CONDITIONS
# ==============================

# 4.1 BMI
height = float(input("Enter height in meters: "))
weight = float(input("Enter weight in kilograms: "))
BMI = weight / (height**2)
if BMI >= 30:
    print("Obesity")
elif BMI >= 25:
    print("Overweight")
elif BMI >= 18.5:
    print("Normal")
else:
    print("Underweight")

# 4.2 City to Country
Australia = ["Sydney", "Melbourne", "Brisbane", "Perth"]
UAE = ["Dubai", "Abu Dhabi", "Sharjah", "Ajman"]
India = ["Mumbai", "Bangalore", "Chennai", "Delhi"]

city = input("Enter a city name: ")

if city in Australia:
    print(f"{city} is in Australia")
elif city in UAE:
    print(f"{city} is in UAE")
elif city in India:
    print(f"{city} is in India")
else:
    print("City not found!")

# 4.3 Two cities same country
city1 = input("Enter first city: ")
city2 = input("Enter second city: ")

def find_country(city):
    if city in Australia: return "Australia"
    if city in UAE: return "UAE"
    if city in India: return "India"
    return None

c1 = find_country(city1)
c2 = find_country(city2)

if c1 and c2 and c1 == c2:
    print(f"Both cities are in {c1}")
else:
    print("They don't belong to the same country")

# ==============================
# 5. FOR LOOP
# ==============================
import random

# 5.1 Dice Rolling
rolls = [random.randint(1,6) for _ in range(20)]
print("Dice Rolls:", rolls)
print("Count of 6s:", rolls.count(6))
print("Count of 1s:", rolls.count(1))

two_sixes = sum(1 for i in range(len(rolls)-1) if rolls[i] == 6 and rolls[i+1] == 6)
print("Two 6s in a row:", two_sixes)

# 5.2 Jumping Jacks
total = 100
done = 0
while done < total:
    done += 10
    tired = input("Are you tired? (yes/no): ").lower()
    if tired in ["yes", "y"]:
        skip = input("Do you want to skip remaining sets? (yes/no): ").lower()
        if skip in ["yes", "y"]:
            print(f"You completed a total of {done} jumping jacks.")
            break
        else:
            print(f"{total - done} jumping jacks remaining.")
    else:
        print(f"{total - done} jumping jacks remaining.")
else:
    print("Congratulations! You completed the workout.")
