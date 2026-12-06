
from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)


# DATABASE CONNECTION
def get_db_connection():
    conn = sqlite3.connect("travel_planner.db")
    conn.row_factory = sqlite3.Row
    return conn


# CREATE DATABASE TABLE
def init_db():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS trips (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            destination TEXT NOT NULL,
            travelers INTEGER,
            travel_days INTEGER,
            budget REAL,
            transportation REAL,
            accommodation REAL,
            food REAL,
            tourist_attractions REAL,
            shopping REAL,
            other_expenses REAL,
            total_expenses REAL,
            remaining_budget REAL,
            budget_status TEXT
        )
    """)

    conn.commit()
    conn.close()


# CREATE THE DATABASE WHEN THE APP STARTS
init_db()


# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")


# NEW TRIP PAGE
@app.route("/new-trip", methods=["GET", "POST"])
def new_trip():

    if request.method == "POST":

        destination = request.form["destination"]
        travelers = int(request.form["travelers"])
        travel_days = int(request.form["travel_days"])

        budget = float(request.form["budget"])

        transportation = float(request.form["transportation"])
        accommodation = float(request.form["accommodation"])
        food = float(request.form["food"])
        attractions = float(request.form["attractions"])
        shopping = float(request.form["shopping"])
        other = float(request.form["other"])

        # COMPUTE TOTAL EXPENSES
        total_expenses = (
            transportation
            + accommodation
            + food
            + attractions
            + shopping
            + other
        )

        # COMPUTE REMAINING BUDGET
        remaining_budget = budget - total_expenses

        # DETERMINE BUDGET STATUS
        if remaining_budget > 0:
            status = "Within Budget!"

        elif remaining_budget == 0:
            status = "Budget Fully Used!"

        else:
            status = "Over Budget!"

        # STORE TRIP INFORMATION IN A DICTIONARY
        trip_summary = {
            "destination": destination,
            "travelers": travelers,
            "travel_days": travel_days,
            "budget": budget,
            "transportation": transportation,
            "accommodation": accommodation,
            "food": food,
            "attractions": attractions,
            "shopping": shopping,
            "other": other,
            "total_expenses": total_expenses,
            "remaining_budget": remaining_budget,
            "status": status
        }

        # SAVE TRIP TO DATABASE
        conn = get_db_connection()

        conn.execute("""
            INSERT INTO trips (
                destination,
                travelers,
                travel_days,
                budget,
                transportation,
                accommodation,
                food,
                tourist_attractions,
                shopping,
                other_expenses,
                total_expenses,
                remaining_budget,
                budget_status
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            destination,
            travelers,
            travel_days,
            budget,
            transportation,
            accommodation,
            food,
            attractions,
            shopping,
            other,
            total_expenses,
            remaining_budget,
            status
        ))

        conn.commit()
        conn.close()

        # DISPLAY COMPLETED TRIP
        return render_template(
            "new_trip.html",
            trip=trip_summary,
            completed=True
        )

    return render_template(
        "new_trip.html",
        completed=False
    )


# VIEW EXISTING TRIPS
@app.route("/view-trips")
def view_trips():

    conn = get_db_connection()

    trips = conn.execute("""
        SELECT
            id,
            destination,
            travelers,
            travel_days,
            budget,
            transportation,
            accommodation,
            food,
            tourist_attractions AS attractions,
            shopping,
            other_expenses AS other,
            total_expenses,
            remaining_budget,
            budget_status AS status
        FROM trips
        ORDER BY id DESC
    """).fetchall()

    conn.close()

    # CONVERT DATABASE ROWS INTO DICTIONARIES
    trips = [dict(trip) for trip in trips]

    return render_template(
        "view_trips.html",
        trips=trips
    )


# EXIT PAGE
@app.route("/exit")
def exit_app():

    conn = get_db_connection()

    trip_count = conn.execute(
        "SELECT COUNT(*) FROM trips"
    ).fetchone()[0]

    conn.close()

    return render_template(
        "exit.html",
        trip_count=trip_count
    )


# RUN FLASK APPLICATION
if __name__ == "__main__":
    app.run(debug=True)
