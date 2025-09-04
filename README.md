# ✈️Airline Reservation System

A Python + MySQL based Airline Reservation System where users can:
- View available flights
- Book tickets with class, food, and luggage options
- Calculate dynamic fares
- View all reservations

## Features
- Flights, Passengers, Reservations, ClassType, Food, Luggage tables
- Fare calculation with multipliers and add-ons
- Seat allocation with availability check
- SQL backend with constraints for data integrity

##  Tech Stack
- Python (mysql-connector)
- MySQL Database
- Command Line Interface (CLI)

##  Setup Instructions
1. Clone this repo
2. Import the schema:
   ```sql
   mysql -u root -p < airline db.sql
