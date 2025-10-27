import os
import pandas as pd
from flask import Flask, request, jsonify, send_from_directory, render_template
from flask_cors import CORS

# ---------- CONFIG ----------
EXCEL_FILE = "orders.xlsx"

# ---------- CREATE APP ----------
app = Flask(__name__, static_folder="images", template_folder="templates")
CORS(app)

# ---------- CREATE EXCEL IF MISSING ----------
if not os.path.exists(EXCEL_FILE):
    df = pd.DataFrame(columns=["order_id", "items", "total", "status"])
    df.to_excel(EXCEL_FILE, index=False)
    print(f"{EXCEL_FILE} created.")

# ---------- ROUTES ----------
@app.route("/")
def home():
    # Serve main page
    return render_template("index.html")

@app.route("/images/<path:filename>")
def serve_images(filename):
    # Serve image files
    return send_from_directory("images", filename)

@app.route("/order", methods=["POST"])
def receive_order():
    data = request.json
    if not data:
        return jsonify({"status": "fail", "reason": "No data received"}), 400

    df = pd.read_excel(EXCEL_FILE)
    order_id = len(df) + 1
    new_row = {
        "order_id": order_id,
        "items": str(data.get("items", [])),
        "total": data.get("total", 0),
        "status": "pending"
    }
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    df.to_excel(EXCEL_FILE, index=False)
    print(f"✅ Received order #{order_id}: {data}")
    return jsonify({"status": "success", "order_id": order_id})

@app.route("/orders", methods=["GET"])
def get_orders():
    df = pd.read_excel(EXCEL_FILE)
    orders = []
    for _, row in df.iterrows():
        orders.append({
            "order_id": int(row["order_id"]),
            "items": eval(row["items"]),
            "total": float(row["total"]),
            "status": row["status"]
        })
    return jsonify(orders)

@app.route("/update_order_status", methods=["POST"])
def update_order_status():
    data = request.json
    order_id = int(data.get("order_id", 0))
    new_status = data.get("status", "pending")

    df = pd.read_excel(EXCEL_FILE)
    df.loc[df["order_id"] == order_id, "status"] = new_status
    df.to_excel(EXCEL_FILE, index=False)
    return jsonify({"status": "success"})

@app.route("/health")
def health():
    return {"status": "ok", "message": "Server running fine"}

# ---------- RUN APP ----------
if __name__ == "__main__":
    # Render automatically provides a PORT environment variable for WAN access
    port = int(os.environ.get("PORT", 5000))
    # host=0.0.0.0 makes it accessible externally
    app.run(host="0.0.0.0", port=port)
