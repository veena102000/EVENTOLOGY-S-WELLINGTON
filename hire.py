from flask import Flask, request, jsonify
from flask_cors import CORS
import smtplib
from email.message import EmailMessage

app = Flask(__name__)
CORS(app)

# SMTP settings
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
EMAIL_ADDRESS = "lasyapriya1011@gmail.com"  # sender
EMAIL_PASSWORD = "vsuy xhch heab vghj"  # Gmail app password
MANAGER_EMAIL = "boggulaveena48@gmail.com"  # recipient


@app.route("/submit", methods=["POST"])
def submit_order():
    try:
        # Extract form data
        cart_summary = request.form.get("cartSummary").strip()
        customer_name = request.form.get("customerName").strip()
        customer_phone = request.form.get("customerPhone").strip()
        hire_date = request.form.get("hireDate").strip()
        return_date = request.form.get("returnDate").strip()
        customer_address = request.form.get("customerAddress").strip()

        # Debug log
        print("Form received:")
        print("Name:", customer_name)
        print("Phone:", customer_phone)
        print("Hire Date:", hire_date)
        print("Return Date:", return_date)
        print("Address:", customer_address)
        print("Cart Summary:", cart_summary)

        if not cart_summary:
            return jsonify({"error": "Cart is empty"}), 400

        # Fallback if customer_name is empty to avoid quote_from_bytes error
        from_name = customer_name if customer_name else "Customer"

        # Create email body
        body = f"""
A new hire order has been submitted:

Customer Name: {customer_name}
Phone: {customer_phone}
Address: {customer_address}
Hire Date: {hire_date}
Return Date: {return_date}

Items Ordered:
{cart_summary}
"""

        # Create the email
        msg = EmailMessage()
        msg.set_content(body)
        msg["Subject"] = f"New Hire Order from {from_name}"
        msg["From"] = f"{customer_name} <{EMAIL_ADDRESS}>"
        msg["To"] = MANAGER_EMAIL

        # Send the email
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.send_message(msg)

        return jsonify({"message": "Order submitted successfully!"}), 200

    except Exception as e:
        print("Error:", e)
        return jsonify({"error": f"Failed to process order: {str(e)}"}), 500


if __name__ == "__main__":
    app.run(debug=True)
