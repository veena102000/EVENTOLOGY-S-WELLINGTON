import os
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from werkzeug.utils import secure_filename
from datetime import datetime
import urllib.parse

app = Flask(__name__)
CORS(app)

# Configuration
EVENT_MANAGER_EMAIL = "boggulaveena48@gmail.com "  # Receiver email
SENDER_EMAIL = "lasyapriya1011@gmail.com"  # Your Gmail
SENDER_PASSWORD = "vsuy xhch heab vghj"  # App password
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587


def convert_to_12hr(time_24):
    """Convert 24-hour HH:MM string to 12-hour format with AM/PM"""
    t = datetime.strptime(time_24, "%H:%M")
    return t.strftime("%I:%M %p").lstrip("0")


@app.route("/")
def index():
    # Render your form HTML (make sure email.html is in templates folder)
    return render_template("email.html")


@app.route("/submit", methods=["POST"])
def submit():
    try:
        # Get form fields
        name = request.form.get("name")
        email = request.form.get("email")
        phone = request.form.get("phone")
        event_type = request.form.get("eventType")
        location = request.form.get("location")

        date = request.form.get("date")
        event_time_24 = request.form.get("eventTime")
        pickup_time_24 = request.form.get("pickupTime")
        message = request.form.get("message")
        image = request.files.get("image")

        # Convert times to 12-hour format with AM/PM
        event_time = convert_to_12hr(event_time_24) if event_time_24 else ""
        pickup_time = convert_to_12hr(pickup_time_24) if pickup_time_24 else ""
        # URL encode the location for Google Maps link

        location = request.form.get("location")  # e.g. "72 hokioi drive ,kenepuru"
        maps_query = urllib.parse.quote(location)
        maps_url = f"https://www.google.com/maps/search/?api=1&query={maps_query}"
        # Create HTML with clickable location text (the location itself)
        location_html = f'<a href="{maps_url}" target="_blank"  style="color: inherit; text-decoration: none;">{location}</a>'

        # Save uploaded image if present
        image_filename = ""
        upload_path = ""
        if image and image.filename != "":
            image_filename = secure_filename(image.filename)
            upload_folder = "uploads"
            os.makedirs(upload_folder, exist_ok=True)
            upload_path = os.path.join(upload_folder, image_filename)
            image.save(upload_path)

        # Compose email body
        body_html = f"""
<div style="background-color: #9e9cdf; padding: 20px; border-radius: 8px; font-family: Arial, sans-serif; font-size: 16px; color: #333;">
Hello prasanna,<br>
<strong>New Event Booking Details from {name}:</strong><br><br>

  Name: {name}<br>
  Email: {email}<br>
  Phone: {phone}<br>
  Event Type: {event_type}<br>
  Location: {location_html}<br>
  Event Date: {date}<br>
 Event Time: {event_time}<br>
  Pickup Time: {pickup_time}<br>
  Additional Message: {message}
</div>
"""

        # Compose email
        msg = MIMEMultipart("alternative")
        msg["From"] = SENDER_EMAIL
        msg["To"] = EVENT_MANAGER_EMAIL
        msg["Subject"] = f"New Event Booking from {name}"
        msg.attach(MIMEText(body_html, "html"))

        # Attach image if uploaded
        if image_filename:
            with open(upload_path, "rb") as f:
                part = MIMEBase("application", "octet-stream")
                part.set_payload(f.read())
            encoders.encode_base64(part)
            part.add_header(
                "Content-Disposition",
                f"attachment; filename={image_filename}",
            )
            msg.attach(part)

        # Send email via SMTP
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)
        server.quit()

        return jsonify(
            {
                "success": True,
                "message": "Event booked successfully. We will contact you.",
            }
        )

    except Exception as e:
        return jsonify({"success": False, "message": str(e)})


if __name__ == "__main__":
    app.run(debug=True)
