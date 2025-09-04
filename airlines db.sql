create database if not exists airline_db;
use airline_db;

create table flights (
	flight_id int auto_increment key,
    flight_no varchar(10) unique,
    origin varchar(50),
    destination varchar(50),
    arrival_time DATETIME,
    seats_available int check(seats_available>=0),
    base_fare decimal(10,2) default 0.00
    ) engine=InnoDB;
    
create table passengers (
	passenger_id int auto_increment primary key,
    name varchar(100),
    email varchar(100) unique
    )engine=InnoDB;

create table classtype(
	class_id int auto_increment primary key,
    class_name varchar(20) unique,
    price_multiplier decimal(4,2) default 1.00    
    )engine=InnoDB;
    
create table food(
	food_id int auto_increment primary key,
    food_name varchar(50),
    price decimal(8,2)
    )engine=InnoDB;
    
create table luggage(
	luggage_id int auto_increment primary key,
    weight_limit int,
    extra_charge decimal(8,2)
    )engine=InnoDB;
 
 create table reservations(
	reservation_id int auto_increment primary key,
    flight_id int,
    passenger_id int,
    class_id int,
    food_id int,
    luggage_id int,
    seat_no varchar(5),
    total_fare decimal(10,2),
    booking_time timestamp default current_timestamp,
    unique (flight_id, seat_no),
    foreign key (flight_id) references flights(flight_id),
    foreign key (passenger_id) references passengers(passenger_id),
    foreign key (class_id) references classtype(class_id),
    foreign key (food_id) references food(food_id),
	foreign key (luggage_id) references luggage(luggage_id)
    )engine=InnoDB;


insert into flights (flight_no , origin , destination ,arrival_time , seats_available,base_fare)
values
('20201','DELHI','MUMBAI','2025-08-09 10:55:00',5,5000.00),
('20202','INDORE','GOA','2025-01-02 07:30:00',15,4500.00);

insert into classtype(class_name,price_multiplier)
values
('economy',1.0),('Business',1.5),('First',2.0);

insert into food(food_name, price)
values
('veg meal',300.00),('non-veg meal',500.00),('no meal',0.00);

insert into luggage( weight_limit , extra_charge)
values
(5,0.00),(15,500.00),(45,500.00);


    