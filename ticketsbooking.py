# Movie tickets booking

class Movie:
    def __init__(self, movie_id, name, show_time, price, seats):
        self.movie_id = movie_id
        self.name = name
        self.show_time = show_time
        self.price = price
        self.available_seats = seats

    def display_movie(self):
        print(f"\nMovie Number    : {self.movie_id}")
        print(f"Movie Name      : {self.name}")
        print(f"Show Time       : {self.show_time}")
        print(f"Ticket Price    : ₹{self.price}")
        print(f"Available Seats : {self.available_seats}")

class Theatre:
    def __init__(self):
        self.movies = [
            Movie(1, "Pushpa 2", "10:00 AM", 200, 50),
            Movie(2, "Kalki 2898 AD", "1:00 PM", 250, 40),
            Movie(3, "Devara", "4:00 PM", 180, 35),
            Movie(4, "Salaar", "7:00 PM", 220, 45),
            Movie(5, "Patas", "5:00 PM", 150, 30)
        ]

    def show_movies(self):
        print("\n========== AVAILABLE MOVIES ==========")

        for movie in self.movies:
            movie.display_movie()

    def get_movie(self, movie_number):
        for movie in self.movies:
            if movie.movie_id == movie_number:
                return movie

        return None

# -------------------- Booking Class --------------------

class Booking:
    booking_number = 100

    def __init__(self):
        self.theatre = Theatre()
        self.bookings = []

    def book_ticket(self):
        self.theatre.show_movies()

        try:
            movie_number = int(input("\nEnter Movie Number: "))
        except ValueError:
            print("Please enter a valid movie number.")
            return

        movie = self.theatre.get_movie(movie_number)

        if movie is None:
            print("Movie not found.")
            return

        customer_name = input("Enter Customer Name: ")
        phone = input("Enter Phone Number: ")

        try:
            tickets = int(input("Enter Number of Tickets: "))
        except ValueError:
            print("Please enter a valid number.")
            return

        if tickets <= 0:
            print("Number of tickets should be greater than zero.")
            return

        if tickets > movie.available_seats:
            print(f"Only {movie.available_seats} seat(s) are available.")
            return

        print("\nPayment Method")
        print("1. UPI")
        print("2. Card")
        print("3. Cash")

        payment_choice = input("Choose Payment Method: ")

        if payment_choice == "1":
            payment = "UPI"
        elif payment_choice == "2":
            payment = "Card"
        elif payment_choice == "3":
            payment = "Cash"
        else:
            print("Invalid payment method.")
            return

        total_amount = tickets * movie.price

        Booking.booking_number += 1
        booking_id = "BK" + str(Booking.booking_number)

        movie.available_seats -= tickets

        booking = {
            "booking_id": booking_id,
            "customer_name": customer_name,
            "phone": phone,
            "movie": movie,
            "tickets": tickets,
            "amount": total_amount,
            "payment": payment
        }

        self.bookings.append(booking)

        print("\n========== BOOKING SUCCESSFUL ==========")
        print("Booking ID     :", booking_id)
        print("Customer Name  :", customer_name)
        print("Movie Name     :", movie.name)
        print("Show Time      :", movie.show_time)
        print("Tickets        :", tickets)
        print("Payment Method :", payment)
        print("Total Amount   : ₹", total_amount)
        print("Available Seats:", movie.available_seats)

# -------------------- View All Bookings --------------------

    def view_bookings(self):

        if len(self.bookings) == 0:
            print("\nNo bookings found.")
            return

        print("\n========== ALL BOOKINGS ==========")

        for booking in self.bookings:
            print("\n--------------------------------")
            print("Booking ID     :", booking["booking_id"])
            print("Customer Name  :", booking["customer_name"])
            print("Phone Number   :", booking["phone"])
            print("Movie Name     :", booking["movie"].name)
            print("Show Time      :", booking["movie"].show_time)
            print("Tickets        :", booking["tickets"])
            print("Payment Method :", booking["payment"])
            print("Total Amount   : ₹", booking["amount"])


# -------------------- Print Ticket --------------------

    def print_ticket(self):

        booking_id = input("\nEnter Booking ID: ")

        for booking in self.bookings:

            if booking["booking_id"] == booking_id:

                print("\n===================================")
                print("         MOVIE TICKET")
                print("===================================")
                print("Booking ID     :", booking["booking_id"])
                print("Customer Name  :", booking["customer_name"])
                print("Phone Number   :", booking["phone"])
                print("Movie Name     :", booking["movie"].name)
                print("Show Time      :", booking["movie"].show_time)
                print("Tickets        :", booking["tickets"])
                print("Payment Method :", booking["payment"])
                print("Total Amount   : ₹", booking["amount"])
                print("===================================")
                return

        print("Booking ID not found.")


# -------------------- Cancel Ticket --------------------

    def cancel_ticket(self):

        booking_id = input("\nEnter Booking ID: ")

        for booking in self.bookings:

            if booking["booking_id"] == booking_id:

                print("\nBooked Tickets :", booking["tickets"])

                try:
                    cancel = int(input("Enter number of tickets to cancel: "))
                except ValueError:
                    print("Invalid input.")
                    return

                if cancel <= 0:
                    print("Enter a valid number.")
                    return

                if cancel > booking["tickets"]:
                    print("You cannot cancel more tickets than booked.")
                    return

                refund = cancel * booking["movie"].price

                booking["tickets"] -= cancel
                booking["amount"] -= refund

                # Return seats to theatre
                booking["movie"].available_seats += cancel

                print("\nTicket(s) cancelled successfully.")
                print("Refund Amount : ₹", refund)

                if booking["tickets"] == 0:
                    self.bookings.remove(booking)
                    print("All tickets cancelled.")
                else:
                    print("Remaining Tickets :", booking["tickets"])
                    print("Remaining Amount  : ₹", booking["amount"])

                print("Available Seats :", booking["movie"].available_seats)
                return

        print("Booking ID not found.")

# -------------------- Main Menu --------------------

    def start(self):

        while True:

            print("\n====================================")
            print("     MOVIE TICKET BOOKING SYSTEM")
            print("====================================")
            print("1. View Movies")
            print("2. Book Ticket")
            print("3. View All Bookings")
            print("4. Print Ticket")
            print("5. Cancel Ticket")
            print("6. Exit")

            choice = input("\nEnter your choice: ")

            if choice == "1":
                self.theatre.show_movies()

            elif choice == "2":
                self.book_ticket()

            elif choice == "3":
                self.view_bookings()

            elif choice == "4":
                self.print_ticket()

            elif choice == "5":
                self.cancel_ticket()

            elif choice == "6":
                print("\nThank you!!")
                break

            else:
                print("Invalid choice. Please try again.")


# -------------------- Main Program --------------------

booking = Booking()
booking.start()

