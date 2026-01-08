from flask import Flask, jsonify, request, render_template
from datetime import datetime
import random

app = Flask(__name__)

# Parking slot inventory stored in Python
slots = {
    1: "Available",
    2: "Available",
    3: "Available",
    4: "Available",
    5: "Available"
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/slots", methods=["GET"])
def view_slots():
    return jsonify(slots)

@app.route("/book", methods=["POST"])
def book_slot():
    slot = int(request.json.get("slot_id"))
    name = request.json.get("client_name")

    if slots.get(slot) == "Available":
        slots[slot] = f"Booked by {name}"

        ticket = {
            "ticket_id": "TKT" + str(random.randint(1000,9999)),
            "client": name,
            "slot": slot,
            "entry_time": datetime.now().strftime("%d %b %Y, %I:%M:%S %p")
        }
        return jsonify(ticket)

    return jsonify({"message": "Slot not available"}), 400

if __name__ == "__main__":
    app.run(debug=True)
