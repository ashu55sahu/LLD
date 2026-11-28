from abc import ABC, abstractmethod
from datetime import datetime, timedelta
from encodings.punycode import T
from enum import Enum
from math import ceil
from re import S
from typing import Dict, List

class VehicleType(Enum):
    CAR = 'car'
    BIKE= 'bike'
    TRUCK= 'truck'
class Vehicle:
    def __init__(self,plate:str,vtype:VehicleType):
        self.plate = plate
        self.vtype = vtype

class ParkingSpot:
    def __init__(self,spot_id:str,spot_type:VehicleType):
        self.spot_id = spot_id
        self.spot_type = spot_type
        self.is_occupied= False
    def park(self):
        self.is_occupied= True
        print(f"Spot {self.spot_id} ({self.spot_type.value}) is now occupied.")
    def unpark(self):
        self.is_occupied= False
        print(f"Spot {self.spot_id} ({self.spot_type.value}) is now available.")

class ParkingFloor:
    def __init__(self,floor_id:str,spot_list:List[ParkingSpot]):
        self.floor_id = floor_id
        self.spot_list = spot_list
    
    def find_available_spot(self,vehicle_type:VehicleType):
        for spot in self.spot_list:
            if not spot.is_occupied and spot.spot_type==vehicle_type:
                return spot
        return None

class Ticket:
    def __init__(self,ticket_id:int, vehicle:Vehicle,spot:ParkingSpot,entry_time:datetime):
        self.ticket_id = ticket_id
        self.vehicle = vehicle
        self.spot = spot
        self.entry_time = entry_time

class PricingStrategy(ABC):
    @abstractmethod
    def calculate_fee(self):
        pass

class HourlyPricing(PricingStrategy):
    RATES = { VehicleType.BIKE:20,
              VehicleType.CAR:40,
              VehicleType.TRUCK:60
    }

    def calculate_fee(self,ticket: Ticket,exit_time:datetime=None):
        elapsed_seconds = (exit_time - ticket.entry_time).total_seconds()
        billed_minutes = max(1, ceil(elapsed_seconds / 60))
        rate = self.RATES[ticket.vehicle.vtype]
        fee = rate * billed_minutes
        print(f"Fee:{fee} | Vehicle: {ticket.vehicle.plate} | Minutes: {billed_minutes}")
        return fee
class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self,amount:float):
        pass
class CashPayment(PaymentStrategy):
    def pay(self, amount:int):
        ans = input(f"Cash Payment of {amount} recieved? (y/N)? ").strip().lower()
        return ans in ["y","yes"] 
    
class UPIPayment(PaymentStrategy):
    def __init__(self, upi_id:str):
        self.upi_id = upi_id
    def pay(self,amount:float):
        print(f"Paid {amount} by UPI id: {self.upi_id}")
        return True

class ParkingLot:

    def __init__(self,floors:List[ParkingFloor]):
        self.floors = floors
        self.active_tickets: Dict[int, Ticket] = {}
        self.new_ticket_id=1
        
                 
    def parking_process(self,vehicle:Vehicle):
        for floor in self.floors:
            spot = floor.find_available_spot(vehicle.vtype)
            if spot is not None:
                ticket = Ticket(self.new_ticket_id,
                                    vehicle,
                                    spot,
                                    datetime.now())
                spot.park()
                self.new_ticket_id +=1
                self.active_tickets[ticket.ticket_id]=ticket
                return ticket
        print(f"No parking spot available for vehicle {vehicle.plate} ({vehicle.vtype.value}).")
        
    def unpark_process(self,ticket, pricing:PricingStrategy,payment:PaymentStrategy):

        fee = pricing.calculate_fee(ticket,datetime.now())
        print(f"Fee :{fee}")
        respose =  payment.pay(fee)
        if not respose:
            print("Payment Failed, ticket and spot remains active")
            return None
        ticket.spot.unpark()
        del self.active_tickets[ticket.ticket_id]

# 6. RUN DEMO
if __name__ == "__main__":
    f1 = ParkingFloor(1, [
        ParkingSpot("F1-B1", VehicleType.BIKE),
        ParkingSpot("F1-C1", VehicleType.CAR),
    ])
    f2 = ParkingFloor(2, [ParkingSpot("F2-T1", VehicleType.TRUCK)])

    lot = ParkingLot(floors=[f1, f2])
    pricing = HourlyPricing()

    # Park one vehicle of each supported type.
    bike_ticket = lot.parking_process(Vehicle("KA-01-B1", VehicleType.BIKE))
    car_ticket = lot.parking_process(Vehicle("KA-01-C1", VehicleType.CAR))
    truck_ticket = lot.parking_process(Vehicle("KA-01-T1", VehicleType.TRUCK))

    bike_ticket2 = lot.parking_process(Vehicle("KA-01-B2", VehicleType.BIKE))
    # Set example durations so each vehicle has a visible parking fee.
    if bike_ticket:
        bike_ticket.entry_time = datetime.now() - timedelta(minutes=30)
    if car_ticket:
        car_ticket.entry_time = datetime.now() - timedelta(minutes=60)
    if truck_ticket:
        truck_ticket.entry_time = datetime.now() - timedelta(minutes=90)

    # Unpark each vehicle and pay .
    if bike_ticket:
        lot.unpark_process(bike_ticket, pricing, CashPayment())
    if car_ticket:
        lot.unpark_process(car_ticket, pricing, UPIPayment("car@okicici"))
    if truck_ticket:
        lot.unpark_process(truck_ticket, pricing, UPIPayment("truck@okicici"))
        
# if __name__ == "__main__":
#     class ScenarioPayment(PaymentStrategy):
#         def __init__(self, approved: bool):
#             self.approved = approved

#         def pay(self, amount: float) -> bool:
#             print(f"Simulated payment of {amount}: {self.approved}")
#             return self.approved

#     def check(description: str, passed: bool) -> None:
#         result = "PASS" if passed else "FAIL"
#         print(f"{result}: {description}")

#     floor1 = ParkingFloor("F1", [
#         ParkingSpot("s1", VehicleType.CAR),
#     ])
#     floor2 = ParkingFloor("F2", [
#         ParkingSpot("s2", VehicleType.CAR),
#     ])

#     lot = ParkingLot([floor1, floor2])
#     pricing = PerMinutePricing()

#     car1 = Vehicle("CAR-001", VehicleType.CAR)
#     car2 = Vehicle("CAR-002", VehicleType.CAR)
#     car3 = Vehicle("CAR-003", VehicleType.CAR)

#     # Scenario 1: first car uses the first floor.
#     ticket1 =lot.parking_process(car1)
#     check("Car1 is Parked at s1",
#           ticket1 is not None and ticket1.spot.spot_id == 's1' )
    
#     ticket2 =lot.parking_process(car2)
#     check("Car2 is Parked at s2",
#           ticket2 is not None and ticket2.spot.spot_id == 's2' )
#     if ticket1 is None or ticket2 is None:
#         raise RuntimeError("Parking setup failed; cannot run remaining scenarios.")

#     # Scenario 4: 61 seconds should bill as 2 minutes.
#     ticket1.entry_time = datetime.now() - timedelta(seconds=61)
#     fee = pricing.calculate_fee(ticket1, datetime.now())
#     check("61 seconds is billed as 2 minutes (fee 80)", fee == 80)

#     # Scenario 5: declined payment must keep the spot and ticket active.
#     lot.unpark_process(ticket1, pricing, ScenarioPayment(False))
#     check(
#         "declined payment keeps ticket and spot active",
#         ticket1.spot.is_occupied
#         and ticket1.ticket_id in lot.active_tickets,
#     )

#     # Scenario 6: approved payment frees the spot and removes the ticket.
#     lot.unpark_process(ticket2, pricing, ScenarioPayment(True))
#     check(
#         "approved payment frees spot and closes ticket",
#         not ticket2.spot.is_occupied
#         and ticket2.ticket_id not in lot.active_tickets,
#     )