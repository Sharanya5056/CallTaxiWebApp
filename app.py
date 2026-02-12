from flask import Flask, render_template, request
import taxi_logic

app = Flask(__name__)

# Initialize taxis once at startup
taxi_logic.initialize_taxis()

@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    if request.method == "POST":
        try:
            customer_id = int(request.form["customer_id"])
            pickup = request.form["pickup"]
            drop = request.form["drop"]
            pickup_time = int(request.form["pickup_time"])

            success, message = taxi_logic.book_taxi(
                customer_id, pickup, drop, pickup_time
            )

        except:
            message = "Invalid Input"

    return render_template(
        "index.html",
        taxis=taxi_logic.taxis,
        message=message,
        points=taxi_logic.points,
        format_time=taxi_logic.format_time
    )

if __name__ == "__main__":
    app.run(debug=True)
