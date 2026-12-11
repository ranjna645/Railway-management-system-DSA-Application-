import os
import sys
from flask import Flask, render_template, request, jsonify

# Add project root to sys.path so imports work cleanly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from engine.SRMSEngine import SRMSEngine

app = Flask(__name__)
engine = SRMSEngine()

@app.route('/')
def index():
    return render_template('index.html')

# ===== API ENDPOINTS FOR INTERACTIVE DEMO =====

@app.route('/api/state', methods=['GET'])
def get_state():
    return jsonify({
        "trainsCount": len(engine.get_all_trains()),
        "stationsCount": len(engine.get_graph_stations()),
        "undoCount": len(engine.get_undo_history()),
        "waitlistCount": len(engine.get_waitlist_queue()),
        "heapSize": len(engine.get_heap_items()),
        "trains": engine.get_all_trains(),
        "stations": engine.get_graph_stations()
    })

@app.route('/api/book', methods=['POST'])
def book_ticket():
    data = request.json or {}
    train_number = int(data.get('trainNumber', 12001))
    name = str(data.get('name', '')).strip()
    age = int(data.get('age', 25))
    priority = int(data.get('priority', 5))

    if not name:
        return jsonify({"success": False, "message": "Passenger name is required"})

    res = engine.book_ticket(train_number, name, age, priority)
    return jsonify(res)

@app.route('/api/cancel', methods=['POST'])
def cancel_ticket():
    data = request.json or {}
    train_number = int(data.get('trainNumber', 12001))
    passenger_id = str(data.get('passengerId', ''))

    res = engine.cancel_ticket(train_number, passenger_id)
    return jsonify(res)

@app.route('/api/undo', methods=['POST'])
def undo_action():
    res = engine.undo_last_action()
    return jsonify(res)

@app.route('/api/passengers/<int:train_number>', methods=['GET'])
def get_passengers(train_number):
    passengers = engine.get_passengers(train_number)
    waitlist = engine.get_waitlist_queue()
    history = engine.get_undo_history()
    return jsonify({
        "passengers": passengers,
        "waitlist": waitlist,
        "history": history
    })

@app.route('/api/fare', methods=['GET'])
def calculate_fare_route():
    train_number = int(request.args.get('trainNumber', 12001))
    discount_percent = float(request.args.get('discountPercent', 10))
    res = engine.calculate_fare_with_discount(train_number, discount_percent)
    return jsonify(res)

@app.route('/api/station-tree', methods=['GET'])
def get_station_tree():
    in_order = engine.get_station_tree_in_order()
    level_order = engine.get_station_tree_level_order()
    tree_structure = engine.station_tree.to_tree_dict()
    bst_structure = engine.bst.to_tree_dict()
    return jsonify({
        "inOrder": in_order,
        "levelOrder": level_order,
        "treeStructure": tree_structure,
        "bstStructure": bst_structure
    })

@app.route('/api/bst-search', methods=['GET'])
def bst_search():
    number = int(request.args.get('number', 12431))
    res = engine.search_train_bst(number)
    return jsonify(res)

@app.route('/api/bst-insert', methods=['POST'])
def bst_insert():
    data = request.json or {}
    number = int(data.get('number', 0))
    name = str(data.get('name', '')).strip()
    source = str(data.get('source', 'New Delhi')).strip()
    destination = str(data.get('destination', 'Mumbai Central')).strip()

    if not number or not name:
        return jsonify({"success": False, "message": "Train number and name are required"})

    res = engine.insert_train_bst(number, name, source, destination)
    res["bstStructure"] = engine.bst.to_tree_dict()
    return jsonify(res)

@app.route('/api/bst-delete', methods=['POST'])
def bst_delete():
    data = request.json or {}
    number = int(data.get('number', 0))
    if not number:
        return jsonify({"success": False, "message": "Train number is required"})

    res = engine.delete_train_bst(number)
    res["bstStructure"] = engine.bst.to_tree_dict()
    return jsonify(res)


@app.route('/api/network', methods=['GET'])
def network_reachability():
    start = request.args.get('start', 'New Delhi')
    end = request.args.get('end', 'Sealdah')
    bfs = engine.bfs_reachability(start, end)
    dfs = engine.dfs_reachability(start, end)
    graph_data = engine.graph.get_graph_data()
    return jsonify({"bfs": bfs, "dfs": dfs, "graphData": graph_data})


@app.route('/api/train-search', methods=['GET'])
def train_search():
    name = request.args.get('name', 'Rajdhani')
    number = int(request.args.get('number', 12001))
    res = engine.search_train(name, number)
    return jsonify(res)

@app.route('/api/merge-sort-trains', methods=['GET'])
def merge_sort_trains():
    by_field = request.args.get('by', 'number')
    res = engine.sort_trains_merge_sort(by_field)
    return jsonify(res)

@app.route('/api/binary-search-number', methods=['GET'])
def binary_search_number():
    num_str = request.args.get('number', '12431')
    try:
        number = int(num_str)
    except ValueError:
        number = 12431
    res = engine.search_train_by_number_binary(number)
    return jsonify(res)

@app.route('/api/binary-search-name', methods=['GET'])
def binary_search_name():
    name = request.args.get('name', 'Rajdhani')
    res = engine.search_train_by_name_binary(name)
    return jsonify(res)

@app.route('/api/waitlist-priority', methods=['POST'])
def add_waitlist_priority():
    data = request.json or {}
    name = str(data.get('name', 'VIP')).strip()
    priority = int(data.get('priority', 1))
    engine.push_waitlist_priority(name, priority)
    return jsonify({"success": True, "heap": engine.get_heap_items()})

@app.route('/api/waitlist-dispatch', methods=['GET'])
def dispatch_waitlist_priority():
    res = engine.pop_waitlist_priority()
    return jsonify(res)

@app.route('/api/phase3/analytics', methods=['GET'])
def phase3_analytics():
    return jsonify(engine.get_phase3_analytics())

@app.route('/api/phase3/filter', methods=['POST', 'GET'])
def phase3_filter():
    if request.method == 'POST':
        filters = request.json or {}
    else:
        filters = {
            "query": request.args.get('query', ''),
            "source": request.args.get('source', 'ALL'),
            "destination": request.args.get('destination', 'ALL'),
            "category": request.args.get('category', 'ALL'),
            "minFare": float(request.args.get('minFare', 0)),
            "maxFare": float(request.args.get('maxFare', 100000)),
            "minDistance": float(request.args.get('minDistance', 0)),
            "maxDistance": float(request.args.get('maxDistance', 100000)),
            "availability": request.args.get('availability', 'ALL'),
            "sortBy": request.args.get('sortBy', 'number')
        }
    res = engine.filter_phase3_trains(filters)
    return jsonify(res)

@app.route('/api/phase3/benchmark', methods=['GET'])
def phase3_benchmark():
    return jsonify(engine.get_phase3_benchmarks())

@app.route('/api/route-finder', methods=['GET'])
def find_route():
    start = request.args.get('start', 'New Delhi')
    end = request.args.get('end', 'Thiruvananthapuram')
    min_stops = int(request.args.get('minStops', 2))
    res = engine.find_route(start, end, min_stops=min_stops)
    return jsonify(res)

@app.route('/api/seat-allocation', methods=['POST'])
def allocate_seats():
    data = request.json or {}
    group = data.get('group', [
        {"id": "G1", "name": "Ramesh (Grandfather)", "age": 68, "pref": "LB"},
        {"id": "G2", "name": "Kavita (Grandmother)", "age": 65, "pref": "LB"},
        {"id": "G3", "name": "Vikas (Father)", "age": 42, "pref": "ANY"},
        {"id": "G4", "name": "Ananya (Child)", "age": 9, "pref": "ANY"}
    ])
    occupied = data.get('occupied', [1, 2, 5, 6, 13, 14])
    total_seats = int(data.get('totalSeats', 24))
    require_contiguous = bool(data.get('requireContiguous', True))
    res = engine.allocate_group(group, occupied, total_seats, require_contiguous=require_contiguous)
    return jsonify(res)

@app.route('/api/phase4/dataset', methods=['GET'])
def phase4_dataset():
    from data.phase4_dataset import (
        STATION_DIRECTORY, NETWORK_EDGES, CARGO_CONSIGNMENTS,
        PRESET_GROUPS, PRESET_OCCUPIED_SEATS, TOTAL_COACH_SEATS, get_coach_seat_metadata
    )
    return jsonify({
        "stations": STATION_DIRECTORY,
        "networkEdges": [{"from": e[0], "to": e[1], "distance": e[2], "fare": e[3], "hours": e[4]} for e in NETWORK_EDGES],
        "cargoConsignments": CARGO_CONSIGNMENTS,
        "presetGroups": PRESET_GROUPS,
        "presetOccupiedSeats": PRESET_OCCUPIED_SEATS,
        "totalCoachSeats": TOTAL_COACH_SEATS,
        "coachSeatMetadata": get_coach_seat_metadata(TOTAL_COACH_SEATS)
    })

@app.route('/api/phase4/analytics', methods=['GET'])
def phase4_analytics():
    return jsonify(engine.get_phase4_greedy_analytics())

@app.route('/api/phase4/greedy-activity-selection', methods=['GET', 'POST'])
def phase4_greedy_activity():
    return jsonify(engine.run_greedy_activity_selection())

@app.route('/api/phase4/greedy-platform-allocation', methods=['GET', 'POST'])
def phase4_greedy_platforms():
    return jsonify(engine.run_greedy_platform_allocation())

@app.route('/api/phase4/greedy-cargo', methods=['GET', 'POST'])
@app.route('/api/phase4/cargo-knapsack', methods=['POST', 'GET'])
def phase4_cargo_knapsack():
    if request.method == 'POST':
        data = request.json or {}
        capacity = float(data.get('capacity', data.get('capacityKg', 600.0)))
    else:
        capacity = float(request.args.get('capacity', request.args.get('capacityKg', 600.0)))
    return jsonify(engine.run_greedy_cargo_knapsack(capacity_kg=capacity))

@app.route('/api/phase4/decision-simulation', methods=['POST'])
def phase4_decision_simulation():
    data = request.json or {}
    origin = data.get('origin', 'NDLS')
    destination = data.get('destination', 'PNBE')
    group = data.get('group', [
        {"id": "P1", "name": "Ramesh (Grandfather)", "age": 68, "pref": "LB"},
        {"id": "P2", "name": "Kavita (Grandmother)", "age": 65, "pref": "LB"},
        {"id": "P3", "name": "Vikas (Father)", "age": 42, "pref": "ANY"},
        {"id": "P4", "name": "Ananya (Child)", "age": 9, "pref": "ANY"}
    ])
    cargo_kg = int(data.get('cargoCapacityKg', 600))
    min_stops = int(data.get('minStops', 2))
    res = engine.simulate_decision(origin, destination, group, cargo_kg=cargo_kg, min_stops=min_stops)
    return jsonify(res)

if __name__ == '__main__':
    print("=" * 60)
    print(" Starting Smart Railway Management System Web App (Python Flask)")
    print(" Open browser at: http://127.0.0.1:5000")
    print("=" * 60)
    app.run(host='127.0.0.1', port=5000, debug=True)
