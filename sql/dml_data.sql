INSERT INTO Users (username, password, role) VALUES
('admin_melike', 'admin123', 'admin'),
('staff_john', 'staff123', 'employee'),
('staff_sarah', 'staff456', 'employee'),
('passenger_ali', 'pass123', 'passenger'),
('passenger_ayse', 'pass456', 'passenger');

INSERT INTO Airports (airport_code, airport_name, city, country) VALUES
('ECN', 'Ercan International Airport', 'Nicosia', 'Cyprus'),
('IST', 'Istanbul Airport', 'Istanbul', 'Turkey'),
('LHR', 'Heathrow Airport', 'London', 'UK'),
('JFK', 'John F. Kennedy Airport', 'New York', 'USA'),
('DXB', 'Dubai International Airport', 'Dubai', 'UAE');

INSERT INTO Aircrafts (model, manufacturer, capacity) VALUES
('Boeing 737', 'Boeing', 180),
('Airbus A320', 'Airbus', 150),
('Boeing 777', 'Boeing', 300),
('Airbus A380', 'Airbus', 500),
('Embraer E190', 'Embraer', 100);

INSERT INTO Passengers (first_name, last_name, passport_number, email, phone) VALUES
('Ali', 'Yilmaz', 'U12345678', 'ali@gmail.com', '+905331112233'),
('Ayse', 'Demir', 'U87654321', 'ayse@hotmail.com', '+905421112233'),
('John', 'Smith', 'UK9998887', 'john@yahoo.com', '+447700900000'),
('Maria', 'Garcia', 'ES1122334', 'maria@gmail.com', '+34600123456'),
('Ahmed', 'Khan', 'PK5566778', 'ahmed@gmail.com', '+971501234567');

INSERT INTO Flights (flight_number, departure_time, arrival_time, status, origin_code, destination_code, aircraft_id) VALUES
('TK960', '2025-12-25 08:00:00', '2025-12-25 09:30:00', 'Scheduled', 'ECN', 'IST', 1),
('BA001', '2025-12-26 10:00:00', '2025-12-26 14:00:00', 'Scheduled', 'LHR', 'JFK', 3),
('EK123', '2025-12-27 15:00:00', '2025-12-27 19:00:00', 'Delayed', 'DXB', 'LHR', 4),
('TK961', '2025-12-28 18:00:00', '2025-12-28 19:30:00', 'Scheduled', 'IST', 'ECN', 2),
('CY101', '2025-12-29 07:00:00', '2025-12-29 11:00:00', 'Scheduled', 'ECN', 'LHR', 1);

INSERT INTO Bookings (booking_date, seat_number, price, flight_id, passenger_id) VALUES
('2025-12-01', '12A', 150.00, 1, 1),
('2025-12-02', '14B', 150.00, 1, 2),
('2025-12-03', '1A', 1200.00, 2, 3),
('2025-12-05', '20C', 500.00, 3, 4),
('2025-12-06', '12B', 150.00, 4, 1);