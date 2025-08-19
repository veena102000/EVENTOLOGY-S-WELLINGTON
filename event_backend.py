from flask import Flask, request, jsonify
from flask_cors import CORS
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from flask import Flask, request, jsonify, render_template

app = Flask(
    __name__,
)
CORS(app)  # Allow frontend requests
CORS(app, resources={r"/submit": {"origins": "*"}})

# CONFIGURATION
EVENT_MANAGER_EMAIL = "boggulaveena48@gmail.com"  # Replace with your email
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = "lasyapriya1011@gmail.com"  # Your Gmail
SENDER_PASSWORD = "vsuy xhch heab vghj"  # App password or real password


@app.route("/")
def index():
    return render_template("email.html")


@app.route("/submit", methods=["POST"])
def submit():
    data = request.json
    print("Received:", data)
    name = data.get("name")
    email = data.get("email")
    phone = data.get("phone")
    event_type = data.get("eventType")
    date = data.get("date")
    message = data.get("message")

    # Compose the email
    subject = f"New Event Booking from {name}"
    body = f"""
    Name: {name}
    Email: {email}
    Phone: {phone}
    Event Type: {event_type}
    Date: {date}
    Additional Message:
    {message}
    """

    try:
        # Setup the MIME
        msg = MIMEMultipart()
        msg["From"] = SENDER_EMAIL
        msg["To"] = EVENT_MANAGER_EMAIL
        msg["Subject"] = subject
        msg.attach(MIMEText(body, "plain"))

        # Send the email
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)
        server.quit()

        return jsonify({"success": True, "message": "Form submitted successfully."})

    except Exception as e:
        return jsonify({"success": False, "message": str(e)})


if __name__ == "__main__":
    app.run(debug=True)
