from random import randint

class Train:
    def book(self, trainNo, fro, to):
        print("Your ticket has been booked successfully.")
        print(f"Train number: {trainNo}, From: {fro}, To: {to}")
        
    def get_status(self, trainNo):
        print(f"Status of train {trainNo} is available.")


    def get_fare(self, trainNo,fro,to):
        print(f"Fare of train {trainNo} from {fro} to {to} is {randint(100, 500)} Rs.")


t = Train()
t.book(12345, "Delhi", "Mumbai")
t.get_status(12345)
t.get_fare(12345, "Delhi", "Mumbai")