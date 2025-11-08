from flask import Flask, jsonify, request, render_template
from flask_cors import CORS
import csv, random

app = Flask(__name__, static_folder="static", template_folder="templates")
CORS(app)

def load_data():
    data = []
    try:
        with open("data/crimes.csv", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                row["latitude"] = float(row["latitude"])
                row["longitude"] = float(row["longitude"])
                row["severity"] = int(row["severity"])
                data.append(row)
    except FileNotFoundError:
        pass
    return data


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/incidents")
def incidents():
    return jsonify(load_data())


@app.route("/api/live_updates")
def live_updates():
    areas = [
        ("Indiranagar", 12.9790, 77.6400),
        ("Koramangala", 12.9350, 77.6140),
        ("Whitefield", 12.9719, 77.7500),
        ("HSR Layout", 12.9121, 77.6412),
        ("Bellandur", 12.9346, 77.6871),
        ("Jayanagar", 12.9259, 77.5937),
        ("Majestic", 12.9775, 77.5713),
        ("Basavanagudi", 12.9424, 77.5731),
        ("Malleswaram", 13.0044, 77.5690),
        ("Vijayanagar", 12.9739, 77.5309),
        ("Marathahalli", 12.9592, 77.6974),
        ("Electronic City", 12.8452, 77.6602),
        ("Hebbal", 13.0358, 77.5970),
        ("RT Nagar", 13.0155, 77.5947),
        ("Banashankari", 12.9184, 77.5732),
        ("Yelahanka", 13.1007, 77.5963),
        ("Rajajinagar", 12.9907, 77.5534),
        ("Banaswadi", 13.0211, 77.6525),
        ("BTM Layout", 12.9165, 77.6101),
        ("HBR Layout", 13.0286, 77.6388),
        ("JP Nagar", 12.9063, 77.5858),
        ("Kalyan Nagar", 13.0223, 77.6393),
        ("Nagarbhavi", 12.9696, 77.5070),
        ("Ulsoor", 12.9780, 77.6190),
        ("KR Puram", 13.0020, 77.6950)
    ]
    types = ["Theft", "Assault", "Robbery", "Burglary", "Vandalism", "Fraud", "Car Theft"]

    new_incidents = []
    for _ in range(random.randint(10, 20)):
        area, lat, lon = random.choice(areas)
        new_incidents.append({
            "area": area,
            "latitude": lat + random.uniform(-0.003, 0.003),
            "longitude": lon + random.uniform(-0.003, 0.003),
            "type": random.choice(types),
            "severity": random.randint(1, 5)
        })

    return jsonify(new_incidents)


conversation_memory = []

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json() or {}
    message = data.get("message", "").lower().strip()
    patrol_trigger = False
    conversation_memory.append({"user": message})

    if "crime" in message or "danger" in message:
        response = "Scanning live data... High activity near MG Road, Indiranagar, and Koramangala!"
        patrol_trigger = True
    elif "patrol" in message or "plan" in message:
        response = "Deploying patrol units across major hotspots in Central and East Bangalore."
        patrol_trigger = True
    elif "safe" in message:
        response = "Whitefield, JP Nagar, and HSR Layout currently show low risk levels."
    elif "summary" in message:
        recent = [m.get("user", "") for m in conversation_memory[-5:] if "user" in m]
        response = f"Summary of last commands: {', '.join(recent)}." if recent else "No previous interactions yet."
    else:
        response = "Monitoring Bangalore citywide... no unusual incidents detected."

    conversation_memory.append({"bot": response})
    return jsonify({"reply": response, "patrol": patrol_trigger})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
