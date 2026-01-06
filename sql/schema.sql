CREATE TABLE Users (
    user_id SERIAL PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(50) NOT NULL,
    role VARCHAR(20) CHECK (role IN ('admin', 'employee', 'passenger'))
);


CREATE TABLE Airports (
    airport_code CHAR(3) PRIMARY KEY,
    airport_name VARCHAR(100) NOT NULL,
    city VARCHAR(50) NOT NULL,
    country VARCHAR(50) NOT NULL
);


CREATE TABLE Aircrafts (
    aircraft_id SERIAL PRIMARY KEY,
    model VARCHAR(50) NOT NULL,
    manufacturer VARCHAR(50),
    capacity INT CHECK (capacity > 0)
);

CREATE TABLE Passengers (
    passenger_id SERIAL PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    passport_number VARCHAR(20) UNIQUE NOT NULL,
    email VARCHAR(100),
    phone VARCHAR(20)
);


CREATE TABLE Flights (
    flight_id SERIAL PRIMARY KEY,
    flight_number VARCHAR(10) NOT NULL,
    departure_time TIMESTAMP NOT NULL,
    arrival_time TIMESTAMP NOT NULL,
    status VARCHAR(20) DEFAULT 'Scheduled',
    origin_code CHAR(3),
    destination_code CHAR(3),
    aircraft_id INT,
    FOREIGN KEY (origin_code) REFERENCES Airports(airport_code),
    FOREIGN KEY (destination_code) REFERENCES Airports(airport_code),
    FOREIGN KEY (aircraft_id) REFERENCES Aircrafts(aircraft_id),
    CHECK (arrival_time > departure_time)
);

CREATE TABLE Bookings (
    booking_id SERIAL PRIMARY KEY,
    booking_date DATE DEFAULT CURRENT_DATE,
    seat_number VARCHAR(5),
    price DECIMAL(10, 2) CHECK (price >= 0),
    flight_id INT,
    passenger_id INT,
    FOREIGN KEY (flight_id) REFERENCES Flights(flight_id),
    FOREIGN KEY (passenger_id) REFERENCES Passengers(passenger_id)
);
