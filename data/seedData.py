from typing import List, Tuple

# Safe imports for TrainRecord and TreeData
try:
    from structures.BinarySearchTree import TrainRecord
except ImportError:
    try:
        from ..structures.BinarySearchTree import TrainRecord
    except ImportError:
        class TrainRecord:
            def __init__(self, number: int, name: str, source: str, destination: str, departure: str, arrival: str, base_fare: float, total_seats: int, available_seats: int, distance: float):
                self.number = number
                self.name = name
                self.source = source
                self.destination = destination
                self.departure = departure
                self.arrival = arrival
                self.base_fare = base_fare
                self.total_seats = total_seats
                self.available_seats = available_seats
                self.distance = distance

            def to_dict(self):
                return {
                    "number": self.number,
                    "name": self.name,
                    "source": self.source,
                    "destination": self.destination,
                    "departure": self.departure,
                    "arrival": self.arrival,
                    "baseFare": self.base_fare,
                    "totalSeats": self.total_seats,
                    "availableSeats": self.available_seats,
                    "distance": self.distance
                }

try:
    from structures.BinaryTree import TreeData
except ImportError:
    try:
        from ..structures.BinaryTree import TreeData
    except ImportError:
        class TreeData:
            def __init__(self, node_id: str, name: str, node_type: str):
                self.id = node_id
                self.name = name
                self.type = node_type

# Phase 3 Full Fleet Dataset Integration
try:
    from data.phase3_dataset import PHASE3_TRAINS, PHASE3_HEAP_ITEMS, PHASE3_PRIORITY_PASSENGERS
except ImportError:
    try:
        from ..data.phase3_dataset import PHASE3_TRAINS, PHASE3_HEAP_ITEMS, PHASE3_PRIORITY_PASSENGERS
    except ImportError:
        PHASE3_TRAINS = []
        PHASE3_HEAP_ITEMS = []
        PHASE3_PRIORITY_PASSENGERS = []

BASE_TRAINS: List[TrainRecord] = [
    TrainRecord(12001, 'Rajdhani Express', 'New Delhi', 'Mumbai Central', '16:55', '08:15', 2500.0, 60, 55, 1384.0),
    TrainRecord(12002, 'Shatabdi Express', 'New Delhi', 'Bhopal', '06:00', '14:00', 1250.0, 50, 48, 705.0),
    TrainRecord(12951, 'Duronto Express', 'Mumbai Central', 'New Delhi', '17:25', '09:55', 2300.0, 55, 50, 1384.0),
    TrainRecord(12259, 'Garib Rath', 'Sealdah', 'New Delhi', '20:00', '12:30', 850.0, 60, 60, 1450.0),
    TrainRecord(12626, 'Kerala Express', 'New Delhi', 'Thiruvananthapuram', '11:25', '05:30', 3100.0, 65, 40, 3050.0),
    TrainRecord(12608, 'Brindavan Express', 'Chennai', 'Bengaluru', '07:15', '13:00', 550.0, 48, 30, 360.0),
    TrainRecord(12007, 'Gatimaan Express', 'Hazrat Nizamuddin', 'Agra Cantt', '08:10', '09:50', 750.0, 40, 35, 188.0),
    TrainRecord(12909, 'Maharaja Express', 'New Delhi', 'Mumbai Central', '19:30', '10:15', 4500.0, 30, 28, 1384.0),
]

TRAINS: List[TrainRecord] = PHASE3_TRAINS if PHASE3_TRAINS else BASE_TRAINS

STATION_TREE: List[TreeData] = [
    TreeData('z1', 'Northern Zone', 'zone'),
    TreeData('z2', 'Southern Zone', 'zone'),
    TreeData('z3', 'Western Zone', 'zone'),
    TreeData('z4', 'Eastern Zone', 'zone'),
    TreeData('d1', 'Delhi Division', 'division'),
    TreeData('d2', 'Agra Division', 'division'),
    TreeData('d3', 'Chennai Division', 'division'),
    TreeData('d4', 'Bengaluru Division', 'division'),
    TreeData('d5', 'Mumbai Division', 'division'),
    TreeData('d6', 'Kolkata Division', 'division'),
    TreeData('s1', 'New Delhi', 'station'),
    TreeData('s2', 'Hazrat Nizamuddin', 'station'),
    TreeData('s3', 'Agra Cantt', 'station'),
    TreeData('s4', 'Chennai', 'station'),
    TreeData('s5', 'Bengaluru', 'station'),
    TreeData('s6', 'Mumbai Central', 'station'),
    TreeData('s7', 'Sealdah', 'station'),
    TreeData('s8', 'Thiruvananthapuram', 'station'),
]

GRAPH_EDGES: List[Tuple[str, str, float, float]] = [
    ('New Delhi', 'Hazrat Nizamuddin', 8.0, 30.0),
    ('Hazrat Nizamuddin', 'Agra Cantt', 188.0, 750.0),
    ('New Delhi', 'Mumbai Central', 1384.0, 2500.0),
    ('Mumbai Central', 'Thiruvananthapuram', 1660.0, 2800.0),
    ('New Delhi', 'Sealdah', 1450.0, 2200.0),
    ('Sealdah', 'Chennai', 1660.0, 2600.0),
    ('Chennai', 'Bengaluru', 360.0, 550.0),
    ('Bengaluru', 'Thiruvananthapuram', 720.0, 1100.0),
    ('Mumbai Central', 'Chennai', 1340.0, 2100.0),
    ('Agra Cantt', 'Mumbai Central', 1196.0, 2000.0),
    ('New Delhi', 'Agra Cantt', 196.0, 780.0),
]
