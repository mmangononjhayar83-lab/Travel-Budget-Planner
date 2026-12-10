
from flask import Flask, render_template, request
import psycopg2
from psycopg2.extras import RealDictCursor
import os

app = Flask(__name__)


# DATABASE CONNECTION
def get_db_connection():
    database_url = os.environ.get("DATABASE_URL")

    if not database_url:
        raise RuntimeError("DATABASE_URL environment variable is missing.")

    return psycopg2.connect(
        database_url,
        sslmode="require",
        cursor_factory=RealDictCursor
    )


# CREATE DATABASE TABLE
def init_db():
    conn = get_db_connection()

    conn.cursor().execute("""
        CREATE TABLE IF NOT EXISTS trips (
            id SERIAL PRIMARY KEY,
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


# CREATE THE DATABASE TABLE WHEN THE APP STARTS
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

        try:
            cursor = conn.cursor()

            cursor.execute("""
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
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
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

        finally:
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

    try:
        cursor = conn.cursor()

        cursor.execute("""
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
        """)

        trips = cursor.fetchall()

    finally:
        conn.close()

    return render_template(
        "view_trips.html",
        trips=trips
    )


# EXIT PAGE
@app.route("/exit")
def exit_app():

    conn = get_db_connection()

    try:
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) AS total FROM trips")

        trip_count = cursor.fetchone()["total"]

    finally:
        conn.close()

    return render_template(
        "exit.html",
        trip_count=trip_count
    )


# RUN FLASK APPLICATION
if __name__ == "__main__":
    app.run(debug=True)