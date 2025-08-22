# Exercise 0: Example (given)
def print_greeting():
    python_is_fun = True
    if python_is_fun:
        print("Python is fun!")
print_greeting()

# helpers
def yes_no_to_bool(s: str) -> bool:
    return s.strip().lower() in ("y", "yes", "true", "t", "1")

def to_int(s: str):
    s = s.strip()
    return int(s) if s.isdigit() else None

# Exercise 1: Vowel or Consonant
def check_letter():
    letter = input("Enter a single letter (a-z): ").strip()
    if len(letter) != 1 or not letter.isalpha():
        print("Invalid entry: please enter exactly one alphabet letter.")
        return
    vowels = set("aeiou")
    if letter.lower() in vowels:
        print(f"The letter {letter} is a vowel.")
    else:
        print(f"The letter {letter} is a consonant.")
check_letter()
# Exercise 2: Old enough to vote?
def check_voting_eligibility():
    raw = input("Please enter your age: ")
    age = to_int(raw)
    if age is None:
        print("Invalid age: please enter a whole number.")
        return
    if age < 0:
        print("Invalid age: cannot be negative.")
        return
    VOTING_AGE = 18
    if age >= VOTING_AGE:
        print("You are eligible to vote.")
    else:
        print(f"You are NOT eligible to vote (need to be at least {VOTING_AGE}).")
check_voting_eligibility()
# Exercise 3: Calculate Dog Years
def calculate_dog_years():
    raw = input("Input a dog's age (in human years): ")
    years = to_int(raw)
    if years is None:
        print("Please enter a whole number for age.")
        return
    if years < 0:
        print("Age cannot be negative.")
        return
    dog_years = years * 10 if years <= 2 else 20 + (years - 2) * 7
    print(f"The dog's age in dog years is {dog_years}.")
calculate_dog_years()
# Exercise 4: Weather Advice
def weather_advice():
    cold = yes_no_to_bool(input("Is it cold? (yes/no): "))
    raining = yes_no_to_bool(input("Is it raining? (yes/no): "))
    if cold and raining:
        print("Wear a waterproof coat.")
    elif cold and not raining:
        print("Wear a warm coat.")
    elif raining and not cold:
        print("Carry an umbrella.")
    else:
        print("Wear light clothing.")
weather_advice()
# Exercise 5: What's the Season?
def determine_season():
    month_str = input("Enter the month of the year (Jan - Dec): ").strip()
    if not month_str:
        print("Please enter a month.")
        return
    key = month_str[:3].title()
    months = {
        "Jan": 1, "Feb": 2, "Mar": 3, "Apr": 4, "May": 5, "Jun": 6,
        "Jul": 7, "Aug": 8, "Sep": 9, "Oct": 10, "Nov": 11, "Dec": 12
    }
    if key not in months:
        print("Invalid month. Use 'Jan'...'Dec'.")
        return
    raw_day = input("Enter the day of the month: ")
    day = to_int(raw_day)
    if day is None:
        print("Day must be a whole number.")
        return
    m = months[key]
    max_days = {1:31,2:29,3:31,4:30,5:31,6:30,7:31,8:31,9:30,10:31,11:30,12:31}[m]
    if not (1 <= day <= max_days):
        print(f"Day must be between 1 and {max_days} for {key}.")
        return
    if (m == 12 and day >= 21) or (m in (1, 2)) or (m == 3 and day <= 19):
        season = "Winter"
    elif (m == 3 and day >= 20) or (m in (4, 5)) or (m == 6 and day <= 20):
        season = "Spring"
    elif (m == 6 and day >= 21) or (m in (7, 8)) or (m == 9 and day <= 21):
        season = "Summer"
    elif (m == 9 and day >= 22) or (m in (10, 11)) or (m == 12 and day <= 20):
        season = "Fall"
    else:
        season = "Unknown"
    print(f"{key} {day:02d} is in {season}.")
determine_season()