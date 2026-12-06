saved_trips = []

import io
from contextlib import redirect_stdout
summary_output = io.StringIO()

def get_expense(prompt):
    while True:
        try:
            amount = float(input(prompt))
            if amount < 0:
                print("Error: please enter an amount.")
            else:
                return amount
        except ValueError:
            print("Invalid input! Please enter numbers only.")


def get_integer(prompt):
 while True:
    try:
        number = int(input(prompt))
        if number <= 0:
            print("Error: Please enter a number greatere than zero.")
        else:
            return number
    except ValueError:
        print("Invalid input! Please enter whole numbers only.")


def travel_planner():
    print("\n === TRAVEL INFORMATION ===")
    destination = input("Enter your travel destination: ")
    travelers = get_integer("Number of travelers: ")
    travel_days = get_integer("How many days will you stay: ")

    print("\n === TRAVEL BUDGET ===")
    budget = get_expense("Enter your total travel budget: ")

    print("\n=== EXPECTED TRAVEL COSTS ===")
    transportation = get_expense("Transportation Cost: ")
    accomodation = get_expense("Accomodation Cost: ")
    food = get_expense("Food Expenses: ")
    attractions = get_expense("Tourist Attractions Cost: ")
    shopping = get_expense("Shopping Cost: ")
    other = get_expense("Others: ")

    total_expenses = transportation + accomodation + food + attractions + shopping + other
    remaining_budget = budget - total_expenses

    print("\n=== BUDGET STATUS ===")
    if remaining_budget > 0:
        print("Status: Within Budget!")
        print(f"You still have {remaining_budget:,.2f} pesos left.")
    elif remaining_budget == 0:
        print("Status: Budget Fully Used!")
        print("You have no remaining budget.")
    else:
        print("Status: Over Budget!")
        print(f"You exceeded your budget by {abs(remaining_budget):,.2f} pesos.")

    with redirect_stdout(summary_output):
        print("\n=== TRAVEL SUMMARY ===")
        print(f"Destination: {destination}")
        print(f"Number of Travelers: {travelers} people")
        print(f"Travel Duration: {travel_days} days")
        print("\n=== EXPENSE BREAKDOWN ===")
        print(f"Transportation: {transportation:,.2f} pesos")
        print(f"Accomodation: {accomodation:,.2f} pesos")
        print(f"Food: {food:,.2f} pesos")
        print(f"attractions: {attractions:,.2f} pesos")
        print(f"shopping: {shopping:,.2f} pesos")
        print(f"Other Expenses: {other:,.2f} pesos")
        print("-------------------------------")
        print(f"Total Budget: {budget:,.2f} pesos")
        print(f"Total Expenses: {total_expenses:,.2f} pesos")   
        print(f"Remaining Budget: {remaining_budget:,.2f} pesos")
        print("\n=== BUDGET STATUS ===")
    if remaining_budget > 0:
        print("Status: Within Budget!")
        print(f"You still have {remaining_budget:,.2f} pesos left.")
    elif remaining_budget == 0:
        print("Status: Budget Fully Used!")
        print("You have no remaining budget.")
    else:
        print("Status: Over Budget!")
        print(f"You exceeded your budget by {abs(remaining_budget):,.2f} pesos.")
    print("\nStatus: Trip Calculation Completed!")

    trip_summary = summary_output.getvalue()
    print(trip_summary)
    saved_trips.append(trip_summary)
    print("Your trip has been added to Existing Trips!")


def view_existing_trip():
    print("-" * 40)
    print("|         EXISTING TRIPS        |".center(40))
    print("-" * 40)
    print("no")
    if len(saved_trips) == 0:
        print("\n No existing trips found.")
        print("Please create a new trip first.")
    else:
        print(f"\nTotal Trips Created: {len(saved_trips)}")
        for number, trip in enumerate(saved_trips, start=1):
            print(f"\nTRIP NUMBER {number}")
            print(trip)


def main_menu():
    while True:
        print("-" * 40)
        print("|         TRAVEL PLANNER        |".center(40))
        print("-" * 40)
        print("=" * 40)
        print("[1] Start a New Trip")
        print("[2] View Previous Trips")
        print("[3] Exit")
        print("=" * 40)

        choice = input("Enter a number: ")

        if choice == "1":
            print("\nStarting a new trip...")
            travel_planner()

        elif choice == "2":
            print("\nViewing existing trips...")
            view_existing_trip()
        
        elif choice == "3":
            print("\nThank you for using Travel Budget Planner!")
            print("Have a safe and happy trip!")
            break

        else:
            print("\nInvalid choice! Please select 1, 2, or 3.")
            print("\nThank you for using Travel Budget Planner!")
            print("--------------------------------------------")
            

main_menu()
