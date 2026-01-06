import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import psycopg2


DB_HOST = "aws-1-ap-northeast-1.pooler.supabase.com"
DB_NAME = "postgres"
DB_USER = "postgres.hwpexxiaystjnhyvcxhi"
DB_PORT = "6543"


DB_PASS = "s2ZkT$qFsRDAD4y"

def get_db_connection():
    try:
        conn = psycopg2.connect(
            host=DB_HOST,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASS,
            port=DB_PORT
        )
        return conn
    except Exception as e:
        messagebox.showerror("Connection Error", f"Error connecting to DB: {e}")
        return None


class LoginWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Flight DBMS - Login")
        self.root.geometry("300x250")

        tk.Label(root, text="Username").pack(pady=5)
        self.entry_user = tk.Entry(root)
        self.entry_user.pack(pady=5)

        tk.Label(root, text="Password").pack(pady=5)
        self.entry_pass = tk.Entry(root, show="*")
        self.entry_pass.pack(pady=5)

        tk.Button(root, text="Login", command=self.login).pack(pady=20)

    def login(self):
        username = self.entry_user.get()
        password = self.entry_pass.get()
        
        conn = get_db_connection()
        if conn:
            cur = conn.cursor()
            query = "SELECT role FROM Users WHERE username = %s AND password = %s"
            cur.execute(query, (username, password))
            result = cur.fetchone()
            conn.close()

            if result:
                role = result[0]
                messagebox.showinfo("Success", f"Welcome, {role}!")
                self.root.destroy()
                launch_dashboard(role)
            else:
                messagebox.showerror("Error", "Invalid Username or Password")


def launch_dashboard(role):
    dash = tk.Tk()
    dash.title(f"Dashboard - Role: {role}")
    dash.geometry("400x400")
    tk.Label(dash, text="Flight Management System", font=("Arial", 16, "bold")).pack(pady=20)
    btn_frame = tk.Frame(dash)
    btn_frame.pack(pady=20)
    tk.Button(btn_frame, text="Manage Flights", width=25, height=2,
              command=lambda: FlightManager(tk.Toplevel())).pack(pady=5)
    tk.Button(btn_frame, text="Manage Passengers", width=25, height=2,
              command=lambda: PassengerManager(tk.Toplevel())).pack(pady=5)
    tk.Button(btn_frame, text="Manage Bookings", width=25, height=2,
              command=lambda: BookingManager(tk.Toplevel())).pack(pady=5)
    dash.mainloop()

class FlightManager:
    def __init__(self, window):
        self.window = window
        self.window.title("Manage Flights")
        self.window.geometry("900x600")

        frame_input = tk.Frame(self.window)
        frame_input.pack(pady=10)
        tk.Label(frame_input, text="Flight No:").grid(row=0, column=0)
        self.entry_flight_no = tk.Entry(frame_input)
        self.entry_flight_no.grid(row=0, column=1)
        tk.Label(frame_input, text="Status:").grid(row=0, column=2)
        self.entry_status = tk.Entry(frame_input)
        self.entry_status.grid(row=0, column=3)

        frame_btns = tk.Frame(self.window)
        frame_btns.pack(pady=10)
        tk.Button(frame_btns, text="Add Flight", command=self.add_flight).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btns, text="Delete Selected", command=self.delete_flight).pack(side=tk.LEFT, padx=5)

        tk.Button(frame_btns, text="Update Status (PL/SQL)", command=self.update_status).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btns, text="Refresh", command=self.load_data).pack(side=tk.LEFT, padx=5)

        self.tree = ttk.Treeview(self.window, columns=("ID", "No", "Origin", "Dest", "Status"), show='headings')
        self.tree.heading("ID", text="ID")
        self.tree.heading("No", text="Flight No")
        self.tree.heading("Origin", text="Origin")
        self.tree.heading("Dest", text="Destination")
        self.tree.heading("Status", text="Status")
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.load_data()

    def load_data(self):
        for row in self.tree.get_children(): self.tree.delete(row)
        conn = get_db_connection()
        if conn:
            cur = conn.cursor()
            cur.execute("SELECT flight_id, flight_number, origin_code, destination_code, status FROM Flights")
            for row in cur.fetchall(): self.tree.insert("", tk.END, values=row)
            conn.close()

    def add_flight(self):
        f_no = self.entry_flight_no.get()
        status = self.entry_status.get()
        conn = get_db_connection()
        if conn:
            try:
                cur = conn.cursor()
                cur.execute("INSERT INTO Flights (flight_number, departure_time, arrival_time, status, origin_code, destination_code, aircraft_id) VALUES (%s, NOW(), NOW() + interval '2 hours', %s, 'ECN', 'IST', 1)", (f_no, status))
                conn.commit()
                messagebox.showinfo("Success", "Flight Added!")
                self.load_data()
            except Exception as e: messagebox.showerror("Error", str(e))
            finally: conn.close()

    def delete_flight(self):
        sel = self.tree.selection()
        if not sel: return
        id_val = self.tree.item(sel)['values'][0]
        conn = get_db_connection()
        if conn:
            cur = conn.cursor()
            cur.execute("DELETE FROM Flights WHERE flight_id = %s", (id_val,))
            conn.commit()
            conn.close()
            self.load_data()

    def update_status(self):
        sel = self.tree.selection()
        if not sel: return
        id_val = self.tree.item(sel)['values'][0]
        new_status = simpledialog.askstring("Update", "Enter new status (e.g., Delayed):")
        if new_status:
            conn = get_db_connection()
            if conn:
                cur = conn.cursor()
                cur.execute("CALL update_flight_status(%s, %s)", (id_val, new_status))
                conn.commit()
                conn.close()
                self.load_data()
                messagebox.showinfo("Updated", "Status updated via PL/SQL Procedure!")

class PassengerManager:
    def __init__(self, window):
        self.window = window
        self.window.title("Manage Passengers")
        self.window.geometry("900x550") 

        frame_input = tk.Frame(self.window)
        frame_input.pack(pady=10)
        tk.Label(frame_input, text="First Name:").grid(row=0, column=0)
        self.entry_fname = tk.Entry(frame_input)
        self.entry_fname.grid(row=0, column=1)
        tk.Label(frame_input, text="Last Name:").grid(row=0, column=2)
        self.entry_lname = tk.Entry(frame_input)
        self.entry_lname.grid(row=0, column=3)
        tk.Label(frame_input, text="Passport:").grid(row=0, column=4)
        self.entry_pass = tk.Entry(frame_input)
        self.entry_pass.grid(row=0, column=5)

        frame_btns = tk.Frame(self.window)
        frame_btns.pack(pady=10)
        tk.Button(frame_btns, text="Add Passenger", command=self.add_pass).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btns, text="Delete Selected", command=self.del_pass).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btns, text="Update Email (PL/SQL)", command=self.update_email_proc).pack(side=tk.LEFT, padx=5)  
        tk.Button(frame_btns, text="Refresh", command=self.load_data).pack(side=tk.LEFT, padx=5)
        self.tree = ttk.Treeview(self.window, columns=("ID", "First", "Last", "Passport", "Email"), show='headings')
        self.tree.heading("ID", text="ID")
        self.tree.heading("First", text="First Name")
        self.tree.heading("Last", text="Last Name")
        self.tree.heading("Passport", text="Passport")
        self.tree.heading("Email", text="Email")
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.load_data()

    def load_data(self):
        for row in self.tree.get_children(): self.tree.delete(row)
        conn = get_db_connection()
        if conn:
            cur = conn.cursor()
            # Updated query to fetch Email too
            cur.execute("SELECT passenger_id, first_name, last_name, passport_number, email FROM Passengers")
            for row in cur.fetchall(): self.tree.insert("", tk.END, values=row)
            conn.close()

    def add_pass(self):
        conn = get_db_connection()
        if conn:
            try:
                cur = conn.cursor()
                # Added 'email' placeholder to insert
                cur.execute("INSERT INTO Passengers (first_name, last_name, passport_number, email) VALUES (%s, %s, %s, 'no-email@test.com')",
                            (self.entry_fname.get(), self.entry_lname.get(), self.entry_pass.get()))
                conn.commit()
                messagebox.showinfo("Success", "Passenger Added! (Check if Trigger capitalized the name)")
                self.load_data()
            except Exception as e: messagebox.showerror("Error", str(e))
            finally: conn.close()

    def del_pass(self):
        sel = self.tree.selection()
        if not sel: return
        id_val = self.tree.item(sel)['values'][0]
        conn = get_db_connection()
        if conn:
            cur = conn.cursor()
            cur.execute("DELETE FROM Passengers WHERE passenger_id = %s", (id_val,))
            conn.commit()
            conn.close()
            self.load_data()


    def update_email_proc(self):
        sel = self.tree.selection()
        if not sel: 
            messagebox.showwarning("Select", "Please select a passenger first!")
            return
            
        id_val = self.tree.item(sel)['values'][0]
        new_email = simpledialog.askstring("Update Email", "Enter new email address:")
        
        if new_email:
            conn = get_db_connection()
            if conn:
                try:
                    cur = conn.cursor()
                    # Calls your new PL/SQL procedure
                    cur.execute("CALL update_passenger_email(%s, %s)", (id_val, new_email))
                    conn.commit()
                    messagebox.showinfo("Success", "Email updated via PL/SQL Procedure!")
                    self.load_data()
                except Exception as e:
                    messagebox.showerror("Error", str(e))
                finally:
                    conn.close()

class BookingManager:
    def __init__(self, window):
        self.window = window
        self.window.title("Manage Bookings")
        self.window.geometry("800x500")
        frame_input = tk.Frame(self.window)
        frame_input.pack(pady=10)
        tk.Label(frame_input, text="Seat No:").grid(row=0, column=0)
        self.entry_seat = tk.Entry(frame_input)
        self.entry_seat.grid(row=0, column=1)
        tk.Label(frame_input, text="Price:").grid(row=0, column=2)
        self.entry_price = tk.Entry(frame_input)
        self.entry_price.grid(row=0, column=3)
        frame_btns = tk.Frame(self.window)
        frame_btns.pack(pady=10)
        tk.Button(frame_btns, text="Book Seat (Flight 1)", command=self.add_book).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btns, text="Delete Selected", command=self.del_book).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btns, text="Refresh", command=self.load_data).pack(side=tk.LEFT, padx=5)
        self.tree = ttk.Treeview(self.window, columns=("ID", "Date", "Seat", "Price"), show='headings')
        self.tree.heading("ID", text="ID")
        self.tree.heading("Date", text="Date")
        self.tree.heading("Seat", text="Seat")
        self.tree.heading("Price", text="Price")
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.load_data()

    def load_data(self):
        for row in self.tree.get_children(): self.tree.delete(row)
        conn = get_db_connection()
        if conn:
            cur = conn.cursor()
            cur.execute("SELECT booking_id, booking_date, seat_number, price FROM Bookings")
            for row in cur.fetchall(): self.tree.insert("", tk.END, values=row)
            conn.close()

    def add_book(self):
        conn = get_db_connection()
        if conn:
            try:
                cur = conn.cursor()
                cur.execute("INSERT INTO Bookings (booking_date, seat_number, price, flight_id, passenger_id) VALUES (CURRENT_DATE, %s, %s, 1, 1)",
                            (self.entry_seat.get(), self.entry_price.get()))
                conn.commit()
                messagebox.showinfo("Success", "Booking Added!")
                self.load_data()
            except Exception as e: messagebox.showerror("Error", str(e))
            finally: conn.close()

    def del_book(self):
        sel = self.tree.selection()
        if not sel: return
        id_val = self.tree.item(sel)['values'][0]
        conn = get_db_connection()
        if conn:
            cur = conn.cursor()
            cur.execute("DELETE FROM Bookings WHERE booking_id = %s", (id_val,))
            conn.commit()
            conn.close()
            self.load_data()

if __name__ == "__main__":
    root = tk.Tk()
    app = LoginWindow(root)
    root.mainloop()