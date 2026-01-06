-- =============================================
-- CMPE344 - Advanced PL/SQL Implementation
-- Contains: Stored Procedures, Functions, Triggers
-- =============================================

-- =============================================
-- SECTION 1: STORED PROCEDURES
-- =============================================

-- 1. Procedure to update flight status (e.g., Delayed, Landed)
CREATE OR REPLACE PROCEDURE update_flight_status(
    p_flight_id INT,
    p_new_status VARCHAR
)
LANGUAGE plpgsql
AS $$
BEGIN
    UPDATE Flights
    SET status = p_new_status
    WHERE flight_id = p_flight_id;
END;
$$;

-- 2. Procedure to securely update passenger email
CREATE OR REPLACE PROCEDURE update_passenger_email(
    p_passenger_id INT,
    p_new_email VARCHAR
)
LANGUAGE plpgsql
AS $$
BEGIN
    UPDATE Passengers
    SET email = p_new_email
    WHERE passenger_id = p_passenger_id;
END;
$$;

-- 3. Procedure to delete/archive old bookings (Maintenance)
CREATE OR REPLACE PROCEDURE delete_old_bookings(
    p_cutoff_date DATE
)
LANGUAGE plpgsql
AS $$
BEGIN
    DELETE FROM Bookings
    WHERE booking_date < p_cutoff_date;
END;
$$;


-- =============================================
-- SECTION 2: STORED FUNCTIONS
-- =============================================

-- 1. Function to calculate total capacity of a specific flight
CREATE OR REPLACE FUNCTION get_flight_capacity(f_id INT)
RETURNS INT AS $$
DECLARE
    total_capacity INT;
BEGIN
    SELECT a.capacity INTO total_capacity
    FROM Aircrafts a
    JOIN Flights f ON a.aircraft_id = f.aircraft_id
    WHERE f.flight_id = f_id;
    
    RETURN total_capacity;
END;
$$ LANGUAGE plpgsql;

-- 2. Function to count how many flights an aircraft has performed
CREATE OR REPLACE FUNCTION count_flights_by_aircraft(ac_id INT)
RETURNS INT AS $$
DECLARE
    flight_count INT;
BEGIN
    SELECT COUNT(*) INTO flight_count
    FROM Flights
    WHERE aircraft_id = ac_id;

    RETURN flight_count;
END;
$$ LANGUAGE plpgsql;

-- 3. Function to calculate total revenue for a specific flight
CREATE OR REPLACE FUNCTION calculate_flight_revenue(f_id INT)
RETURNS DECIMAL(10, 2) AS $$
DECLARE
    total_revenue DECIMAL(10, 2);
BEGIN
    SELECT COALESCE(SUM(price), 0.00) INTO total_revenue
    FROM Bookings
    WHERE flight_id = f_id;

    RETURN total_revenue;
END;
$$ LANGUAGE plpgsql;


-- =============================================
-- SECTION 3: TRIGGERS (AND TRIGGER FUNCTIONS)
-- =============================================

-- 1. Trigger: Automatically Capitalize Passenger Name
-- First, define the function the trigger will call
CREATE OR REPLACE FUNCTION capitalize_name_func()
RETURNS TRIGGER AS $$
BEGIN
    NEW.first_name = UPPER(NEW.first_name);
    NEW.last_name = UPPER(NEW.last_name);
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Then, create the trigger itself
CREATE TRIGGER capitalize_passenger_name
BEFORE INSERT ON Passengers
FOR EACH ROW
EXECUTE FUNCTION capitalize_name_func();


-- 2. Trigger: Prevent Negative Prices in Bookings
-- Trigger Function
CREATE OR REPLACE FUNCTION check_price_func()
RETURNS TRIGGER AS $$
BEGIN
    IF NEW.price < 0 THEN
        RAISE EXCEPTION 'Price cannot be negative!';
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Trigger Definition
CREATE TRIGGER prevent_negative_price
BEFORE INSERT OR UPDATE ON Bookings
FOR EACH ROW
EXECUTE FUNCTION check_price_func();


-- 3. Trigger: Log New Flight / Ensure Default Status
-- Trigger Function
CREATE OR REPLACE FUNCTION set_default_status_func()
RETURNS TRIGGER AS $$
BEGIN
    IF NEW.status IS NULL OR NEW.status = '' THEN
        NEW.status := 'Scheduled';
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Trigger Definition
CREATE TRIGGER ensure_flight_status
BEFORE INSERT ON Flights
FOR EACH ROW
EXECUTE FUNCTION set_default_status_func();