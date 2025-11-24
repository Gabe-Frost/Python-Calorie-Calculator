# Task 1
print("Welcome to the Weekly Weight Change Estimator!\n")

# Task 2
maintenance_input = input("What are your daily maintenance calories? ")
intake_input = input("How many calories did you eat today? ")

# Task 5
try:
    # Task 3
    maintenance = float(maintenance_input)
    intake = float(intake_input)
except ValueError:
    print("\nPlease enter valid numbers next time.")
    exit()
    
# Task 4 
daily_surplus = intake - maintenance
weekly_change = (daily_surplus * 7) / 3500