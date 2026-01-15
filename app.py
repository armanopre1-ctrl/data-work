from flask import Flask, request, jsonify, render_template_string
from datetime import datetime

app = Flask(__name__)
data = {}

@app.route("/update", methods=["POST"])
def update():
    req = request.json
    operator = req.get("operator")
    count = req.get("count")

    if operator:
        data[operator] = {
            "count": count,
            "time": datetime.now().strftime("%H:%M:%S")
        }
    return jsonify({"status": "ok"})

@app.route("/view")
def view():
    html = """
    <html>
    <head>
        <title>Data Work Monitor</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body { font-family: Arial; padding: 15px; }
            h2 { text-align: center; }
            table { width: 100%; border-collapse: collapse; }
            th, td { border: 1px solid #444; padding: 8px; text-align: center; }
            th { background: #f0f0f0; }
        </style>
    </head>
    <body>
        <h2>Live Work Count</h2>
        <table>
            <tr><th>Operator</th><th>Count</th><th>Last Update</th></tr>
            {% for k,v in data.items() %}
            <tr>
                <td>{{k}}</td>
                <td>{{v.count}}</td>
                <td>{{v.time}}</td>
            </tr>
            {% endfor %}
        </table>
    </body>
    </html>
    """
    return render_template_string(html, data=data)

@app.route("/")
def home():
    return "Data Work Server Running"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)