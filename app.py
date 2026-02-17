from flask import Flask, render_template, request
from twilio.rest import Client
from datetime import datetime
import os

app = Flask(__name__)

# Twilio credentials (use environment variables in production)
account_sid = os.environ.get("AC1e008939e0c6b08f36882131975016b0")
auth_token = os.environ.get("3c255e4eed0bb7bb462489875e50774b")

client = Client(account_sid, auth_token)

twilio_number = "whatsapp:+14155238886"

@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    if request.method == "POST":
        name = request.form["name"]
        room = request.form["room"]
        reason = request.form["reason"]
        days = request.form["days"]
        father = request.form["father"]
        principal = request.form["principal"]
        student = request.form["student"]

        approval = True  # simulate warden approval

        if approval:
            body = f"""
LEAVE APPROVED ✅

Student: {name}
Room: {room}
Reason: {reason}
Days: {days}
Date: {datetime.now().strftime('%d-%m-%Y %H:%M')}

Approved by Warden.
"""

            for number in [father, principal, student]:
                client.messages.create(
                    from_=twilio_number,
                    body=body,
                    to=f"whatsapp:{number}"
                )

            message = "Leave Approved & WhatsApp Sent!"

    return render_template("index.html", message=message)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
