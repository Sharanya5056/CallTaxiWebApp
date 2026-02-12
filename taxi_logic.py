# taxi_logic.py

points = ['A', 'B', 'C', 'D', 'E', 'F']

NO_OF_TAXIS = 4
taxis = []

def initialize_taxis():
    global taxis
    taxis = []
    for i in range(NO_OF_TAXIS):
        taxis.append({
            "id": i + 1,
            "current_point": 'A',
            "free_time": 0,
            "total_earnings": 0,
            "bookings": []
        })

def calculate_distance(pickup, drop):
    return abs(points.index(pickup) - points.index(drop)) * 15

def calculate_time(pickup, drop):
    return abs(points.index(pickup) - points.index(drop)) * 60

def calculate_fare(distance):
    if distance <= 5:
        return 100
    return 100 + (distance - 5) * 10

def get_free_taxis(pickup_time):
    return [taxi for taxi in taxis if taxi["free_time"] <= pickup_time]

def distance_to_pickup(taxi, pickup):
    return abs(points.index(taxi["current_point"]) - points.index(pickup))

def format_time(total_minutes):
    hours = total_minutes // 60
    minutes = total_minutes % 60
    return f"{hours:02d}:{minutes:02d}"

def book_taxi(customer_id, pickup, drop, pickup_time):

    free_taxis = get_free_taxis(pickup_time)

    if not free_taxis:
        return False, "No Taxi Available"

    free_taxis.sort(
        key=lambda taxi: (
            distance_to_pickup(taxi, pickup),
            taxi["total_earnings"]
        )
    )

    taxi = free_taxis[0]

    trip_distance = calculate_distance(pickup, drop)
    trip_time = calculate_time(pickup, drop)
    fare = calculate_fare(trip_distance)
    drop_time = pickup_time + trip_time

    booking = {
        "customer_id": customer_id,
        "from": pickup,
        "to": drop,
        "pickup_time": pickup_time,
        "drop_time": drop_time,
        "amount": fare
    }

    taxi["bookings"].append(booking)
    taxi["current_point"] = drop
    taxi["free_time"] = drop_time
    taxi["total_earnings"] += fare

    return True, f"Taxi-{taxi['id']} allotted successfully"
