import mysql.connector as mysql
def get_db():
    return mysql.connect(
        host="127.0.0.1",
        user="root",
        password="632004",
        database="airline_db"
)
    
def show_flights(conn):
    cur=conn.cursor()
    cur.execute("select flight_id, flight_no, origin , destination, arrival_time, seats_available,base_fare from flights\n")
    print("Avaible flights :")
    for (fid,fno,org,dst,arr,seats,fare) in cur.fetchall():
        print(f'ID:{fid} | {fno} |{org}->{dst} | Arrival Time :{arr} | Seats: {seats} | Base Fare: Rupees{fare}')
    cur.close()

def book_tickets(conn):
    show_flights(conn)
    flight_id=int(input('Enter Flight ID to book:'))
    name = input('Passanger Name: ')
    email=input('Passanger Email: ')
    cur=conn.cursor()

    cur.execute('INSERT IGNORE INTO Passengers (name, email) VALUES (%s, %s)',(name,email))
    conn.commit()

    cur.execute('SELECT passenger_id from passengers where email=%s',(email,))
    passenger_id=cur.fetchone()[0]

    cur.execute('select seats_available, base_fare from flights where flight_id=%s',(flight_id,))
    row=cur.fetchone()

    if not row:
        print('Invalid flight id')
        return
    seats, base_fare=row
    if seats<=0:
        print('No seats available!')
        return
    
    cur.execute('select * from classtype')
    print('\n class options:')
    for cid,cname,mult in cur.fetchall():
        print(f'{cid}.{cname} (X {mult})')
    class_id=int(input('Choose class id: '))

    cur.execute('select * from food')
    print("Food options: ")
    for fid, fname, price in cur.fetchall():
        print(f'{fid}.{fname} (Rupees {price})')
    food_id=int(input('Choose food id:'))

    cur.execute('select * from luggage')
    print('\nLuggage options:')
    for lid, weight, charge in cur.fetchall():
        print(f'{lid}.{weight}kg (extra rupees{charge})')
    luggage_id=int(input('Choose luggage id:'))

    cur.execute('select price_multiplier from classtype where class_id=%s',(class_id,))
    multiplier=cur.fetchone()[0]

    cur.execute('select extra_charge from luggage where luggage_id=%s',(luggage_id,))
    luggage_charge=cur.fetchone()[0]

    cur.execute('select price from food where food_id=%s',(food_id,))
    food_price=cur.fetchone()[0]

    total_fare=(base_fare*multiplier)+ food_price +luggage_charge
    seat_no=f'S{seats}'

    cur.execute('insert into reservations (flight_id,passenger_id, class_id, food_id, luggage_id, seat_no, total_fare) values (%s,%s,%s,%s,%s,%s,%s)',
    (flight_id, passenger_id, class_id, food_id, luggage_id, seat_no, total_fare ))

    cur.execute('update flights set seats_available =seats_available-1 where flight_id=%s',(flight_id,))
    conn.commit()

    print(f'\n Ticket booked successfully!')
    print(f'seat no: {seat_no} | Total Fare: Rupees{total_fare:.2f}')
    cur.close()

def reservations(conn):
    cur=conn.cursor()
    cur.execute(''' select r.reservation_id, p.name, f.flight_no, f.origin, f.destination,
                ct.class_name, fd.food_name, lg.weight_limit, r.seat_no,r.total_fare,r.booking_time
                from reservations r
                join passengers p on r.passenger_id=p.passenger_id
                JOIN flights f ON r.flight_id = f.flight_id
                JOIN classtype ct ON r.class_id = ct.class_id
                JOIN food fd ON r.food_id = fd.food_id
                JOIN luggage lg ON r.luggage_id = lg.luggage_id
                ORDER BY r.booking_time DESC''')
    print('\nAll reservations:')
    for row in cur.fetchall():
        (rid, pname, fno, org, dst, cname, food, luggage,seat, fare,time)=row
        print(f'ResID:{rid} | {pname} |Flight:{fno} | {org}->{dst} | class:{cname} | Meal:{food} | luggage:{luggage}kg | seat:{seat} | fare: Rupees{fare} | Time:{time}')
    cur.close()

def main():
    conn = get_db()
    try:
        while True:
            print("\n Airline Reservation System ")
            print("1. Show Flights")
            print("2. Book Ticket")
            print("3. View Reservations")
            print("4. Exit")
            choice = input("Enter choice: ")

            if choice == '1':
                show_flights(conn)
            elif choice == '2':
                book_tickets(conn)
            elif choice == '3':
                reservations(conn)
            elif choice == '4':
                print("Goodbye!")
                break
            else:
                print("Invalid choice.")
    finally:
        conn.close()

if __name__ == "__main__":
    main()


