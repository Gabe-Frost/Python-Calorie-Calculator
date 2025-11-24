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