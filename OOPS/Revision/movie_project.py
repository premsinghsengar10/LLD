class Movie:
    def __init__(self,movie_name : str,total_seats : int, ticket_price : int):
        self.movie_name = movie_name
        self.total_seats = total_seats
        self.ticket_price = ticket_price
        self.booked_seats = 0
        pass

    def book_tickets(self,no_of_tickets : int):
        if no_of_tickets > self.total_seats - self.booked_seats:
            print("No Possible")

        else:
            self.booked_seats = self.booked_seats +  no_of_tickets
            self.total_seats = self.total_seats - no_of_tickets
            print(f"Your ticket is booked")
            print(f"Total Price : {self.ticket_price * no_of_tickets}\n")


    def show_status(self) -> None:
        seatsAvailable = self.total_seats - self.booked_seats
        print(f"Movie Name :{self.movie_name}")
        print(f"Available Seats : {self.total_seats}")
        print(f"Ticket Price {self.ticket_price}\n")


movie1=Movie("Tenet",100,500)
movie1.show_status()
movie1.book_tickets(40)

movie1.show_status()

movie1.book_tickets(70)




    

