import os
import sqlite3
from datetime import date

from flask import Flask, jsonify, render_template_string, request

app = Flask(__name__)
DB = os.getenv("ORDERS_DB", "data/orders.db")

MENU = {
    "Appetizers Platter": ["Spiced Tiger Prawn Cocktail", "Seared Tuna Tataki", "Pepper soup",
                                 "Crispy Suya Wagyu Sliders", "Gourmet Peppered Snail Skewers"],
    "Continental Mains Platter": ["Chicken Alfredo pasta", "Grilled fish and vegetables",
                                "Charred Tomahawk Steak", "Gourmet Seafood Jollof Paella", "Caesar salad"],
    "Bulk Native Soups": ["Fisherman Native Soup 3L 4L" "Afang Soup 3L 4L", "Egusi Soup 3L 4L",
                                "Efo-Riro Soup 3L 4L", "Nkwobi 3L 4L" "Isiewo 3L 4L"],
    "Natural Fresh Fruit Juices": ["Zobo Infusion", "Sunset Berry Infusion", "Green Detox",
                                "Exotic Passion", "The Imperial Red"],
}
SERVICES = ["Food order", "Private chef booking"]

HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Chef-Knowledge</title>
<style>
  body { font-family: Verdana, sans-serif; background: #0f4d3a; color: #1c241f;
         margin: 0; padding: 24px 12px; line-height: 1.6; }
  main { background: #fff; max-width: 640px; margin: auto; padding: 28px;
         border-top: 12px solid #f2a900; }
  h1, h2 { font-family: Georgia, serif; color: #0f4d3a; }
  h1 { font-size: 40px; margin: 0; }
  label { display: block; margin-top: 14px; font-weight: bold; }
  input, select, textarea, button { width: 100%; box-sizing: border-box; padding: 11px;
         font: inherit; border: 1px solid #8a948e; border-radius: 4px; }
  button { margin-top: 18px; background: #b3261e; color: #fff; border: 0; cursor: pointer; }
  .ok, .error { padding: 14px; border-left: 6px solid; }
  .ok { background: #e7f4ec; border-color: #0f4d3a; }
  .error { background: #fdecea; border-color: #b3261e; }
</style>
</head>
<body>
<main>
  <h1>Chef-Knowledge</h1>
  <p>Order freshly made meals and drinks, or book a private chef for your event.</p>

  {% if message %}<p class="ok">{{ message }}</p>{% endif %}
  {% if error %}<p class="error">{{ error }}</p>{% endif %}

  <nav><a href="#menu">Menu</a> | <a href="#about">About us</a> | <a href="#order">Order</a></nav>

  <div id="menu"></div>
  {% for group, items in menu.items() %}
    <h2>{{ group }}</h2>
    <p>{{ items | join(", ") }}</p>
  {% endfor %}

  <h2 id="about">About us</h2>
  <p>Chef-Knowledge brings freshly prepared food to your table and your events.
  We cook African, local and intercontinental dishes, and make fresh juices
  and drinks to go with them.</p>
  <p>Order a meal, or book a private chef for birthdays, weddings, family
  gatherings and office events. Send us your request using the form below.</p>

  <h2 id="order">Place an order or book a chef</h2>
  <form method="POST">
    <label for="service">What do you need?</label>
    <select id="service" name="service">
      {% for s in services %}
      <option {% if form.get('service') == s %}selected{% endif %}>{{ s }}</option>
      {% endfor %}
    </select>

    <label for="name">Your name</label>
    <input id="name" name="name" value="{{ form.get('name', '') }}" required>

    <label for="phone">Phone number</label>
    <input id="phone" name="phone" type="tel" value="{{ form.get('phone', '') }}" required>

    <label for="event_date">Delivery or event date</label>
    <input id="event_date" name="event_date" type="date" min="{{ today }}"
           value="{{ form.get('event_date', '') }}" required>

    <label for="guests">Number of people</label>
    <input id="guests" name="guests" type="number" min="1"
           value="{{ form.get('guests', '') }}" required>

    <label for="details">Dishes, drinks, event type and address</label>
    <textarea id="details" name="details" rows="4" required>{{ form.get('details', '') }}</textarea>

    <button type="submit">Send request</button>
  </form>
  <p>Your chef: {{ chef }}</p>
</main>
</body>
</html>"""


def save_order(values):
    os.makedirs(os.path.dirname(DB) or ".", exist_ok=True)
    con = sqlite3.connect(DB)
    with con:
        con.execute("CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY, "
                    "service, name, phone, event_date, guests, details)")
        cursor = con.execute("INSERT INTO orders (service, name, phone, event_date, "
                             "guests, details) VALUES (?, ?, ?, ?, ?, ?)", values)
    con.close()
    return cursor.lastrowid


@app.route("/", methods=["GET", "POST"])
def home():
    message = error = None
    form = {}

    if request.method == "POST":
        fields = ["service", "name", "phone", "event_date", "guests", "details"]
        form = {f: request.form.get(f, "").strip() for f in fields}

        if not all(form.values()) or form["service"] not in SERVICES:
            error = "Please fill in every box."
        elif not form["guests"].isdecimal() or int(form["guests"]) < 1:
            error = "Number of people must be 1 or more."
        elif form["event_date"] < date.today().isoformat():
            error = "Choose today or a later date."
        else:
            number = save_order([form[f] for f in fields])
            message = f"Thank you, {form['name']}. Your request number is {number}."
            form = {}

    return render_template_string(
        HTML, menu=MENU, services=SERVICES, form=form, message=message, error=error,
        today=date.today().isoformat(), chef=os.getenv("CHEF_NAME", "Chef"))


@app.route("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
