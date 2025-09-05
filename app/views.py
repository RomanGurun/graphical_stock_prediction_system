import os
import sys
import numpy as np
import joblib
from django.shortcuts import render
from django.contrib import messages  # For success/error messages
from .models import StockLog
from django.core.serializers.json import DjangoJSONEncoder
import json

# Set up paths correctly
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_DIR = os.path.join(BASE_DIR, "model", "saved_models")

# Fix sys.path before importing Regression
sys.path.append(os.path.join(BASE_DIR, "model"))
from model.Regression import MultiLinearRegression, DataScaler  # Import properly

def get_available_companies():
    """Fetch the available company names from saved models."""
    files = os.listdir(MODEL_DIR)
    return [f.replace("_model.pkl", "") for f in files if f.endswith("_model.pkl")]

# def home(request):
#     data = {}
#     company_names = get_available_companies()
#     logs = StockLog.objects.all().order_by('-id')[:10]  # Fetch latest 10 logs

#     data = {}
#     chart_labels, open_prices, close_prices, low_prices, volumes = [], [], [], [], []

#     if request.method == "POST":
#         print("POST request received!")
#         print("Received Data:", request.POST)

#         try:
#             company_name = request.POST.get("company")
#             open_val = request.POST.get("open")
#             high_val = request.POST.get("high")
#             low_val = request.POST.get("low")
#             vol_val = request.POST.get("vol")

#             # Convert values to float & Auto-Calculate High & Low
#             open_val = float(open_val) if open_val else None
#             high_val = float(high_val) if high_val else (round(open_val * 1.1, 2) if open_val else None)
#             low_val = float(low_val) if low_val else (round(open_val * 0.9, 2) if open_val else None)
#             vol_val = float(vol_val) if vol_val else None

#             print(f"Company: {company_name}, Open: {open_val}, High: {high_val}, Low: {low_val}, Vol: {vol_val}")

#             if not company_name or None in [open_val, high_val, low_val, vol_val]:
#                 raise ValueError("Missing input values!")

#             # Fix model paths
#             scaler_path = os.path.join(MODEL_DIR, f"{company_name}_scaler.pkl")
#             model_path = os.path.join(MODEL_DIR, f"{company_name}_model.pkl")

#             if not os.path.exists(scaler_path) or not os.path.exists(model_path):
#                 messages.error(request, f"Model or scaler missing for {company_name}. Please try another company.")
#                 return render(request, "home.html", {"data": data, "companies": company_names, "logs": logs})

#             # Load model and scaler properly
#             scaler = joblib.load(scaler_path)
#             model = joblib.load(model_path, mmap_mode=None)

#             # Preprocess and predict
#             X = np.array([[open_val, high_val, low_val, vol_val]])
#             X_scaled = scaler.transform(X)
#             result = model.predict(X_scaled)[0]

#             percentage_change = ((result - open_val) / open_val) * 100
#             difference = result - open_val

#             print(f"Prediction: {result}, % Change: {percentage_change:.2f}, Difference: {difference:.2f}")

#             # Save to database
#             StockLog.objects.create(
#                 company=company_name,
#                 open_price=open_val,
#                 high_price=high_val,
#                 low_price=low_val,
#                 volume=vol_val,
#                 result=result,
#                 percentage_change=percentage_change,
#                 difference=difference,
#             )
#             print("Data saved to database!")

#             # Pass data to template
#             data = {
#                 "company": company_name,
#                 "open": open_val,
#                 "high": high_val,
#                 "low": low_val,
#                 "vol": vol_val,
#                 "result": f"{result:.2f}",
#                 "percentage_change": f"{percentage_change:.2f}",
#                 "difference": f"{difference:.2f}",
#             }
#             messages.success(request, "Stock data submitted successfully!")

#              # ✅ fetch logs only for the selected company
#             company_filter = request.POST.get("company")
#             if company_filter:
#                 logs = StockLog.objects.filter(company=company_filter).order_by("id")
#             else:
#                 logs = StockLog.objects.none()

#             # chart_labels = [log.id for log in logs]   # X-axis: submission IDs (or use date)
#             # open_prices = [log.open_price for log in logs]
#             # close_prices = [log.result for log in logs]
#             # low_prices = [log.low_price for log in logs]
#             # volumes = [log.volume for log in logs]

#             chart_labels = [log.timestamp.strftime("%Y-%m-%d %H:%M") for log in logs]
#             open_prices = [float(log.open_price) for log in logs]    # ✅ convert to float
#             close_prices = [float(log.result) for log in logs]       # ✅ convert to float
#             low_prices = [float(log.low_price) for log in logs]      # ✅ convert to float
#             volumes = [float(log.volume) for log in logs]            # ✅ convert to float


        
#         except Exception as e:
#             messages.error(request, f"Error: {str(e)}")
#             print("Error:", str(e))

#         return render(request, "home.html", {
#             "companies": company_names,
#             "data": data,
#             "chart_labels": chart_labels,
#             "open_prices": open_prices,
#             "close_prices": close_prices,
#             "low_prices": low_prices,
#             "volumes": volumes,
#         })
    
def home(request):
    data = {}
    company_names = get_available_companies()
    chart_labels, open_prices, close_prices, low_prices, volumes = [], [], [], [], []

    if request.method == "POST":
        # Your existing POST logic
        try:
            company_name = request.POST.get("company")
            open_val = float(request.POST.get("open"))
            high_val = float(request.POST.get("high"))
            low_val = float(request.POST.get("low"))
            vol_val = float(request.POST.get("vol"))

            scaler_path = os.path.join(MODEL_DIR, f"{company_name}_scaler.pkl")
            model_path = os.path.join(MODEL_DIR, f"{company_name}_model.pkl")

            scaler = joblib.load(scaler_path)
            model = joblib.load(model_path, mmap_mode=None)

            X = np.array([[open_val, high_val, low_val, vol_val]])
            X_scaled = scaler.transform(X)
            result = float(model.predict(X_scaled)[0])

            percentage_change = ((result - open_val) / open_val) * 100
            difference = result - open_val

            StockLog.objects.create(
                company=company_name,
                open_price=open_val,
                high_price=high_val,
                low_price=low_val,
                volume=vol_val,
                result=result,
                percentage_change=percentage_change,
                difference=difference,
            )

            data = {
                "company": company_name,
                "open": open_val,
                "high": high_val,
                "low": low_val,
                "vol": vol_val,
                "result": result,
                "percentage_change": round(percentage_change, 2),
                "difference": round(difference, 2),
            }

        except Exception as e:
            messages.error(request, f"Error: {str(e)}")

    # ✅ Fetch logs for chart (either POST or GET)
    company_filter = request.POST.get("company") if request.method == "POST" else None
    if company_filter:
        logs = StockLog.objects.filter(company=company_filter).order_by("id")
        chart_labels = [log.timestamp.strftime("%Y-%m-%d %H:%M") for log in logs]
        open_prices = [float(log.open_price) for log in logs]
        close_prices = [float(log.result) for log in logs]
        low_prices = [float(log.low_price) for log in logs]
        volumes = [float(log.volume) for log in logs]

    return render(request, "home.html", {
        "companies": company_names,
        "data": data,
        "chart_labels": json.dumps(chart_labels),
        "open_prices": json.dumps(open_prices),
        "close_prices": json.dumps(close_prices),
        "low_prices": json.dumps(low_prices),
        "volumes": json.dumps(volumes),
    })

# def stocklogs_view(request):
#     datastocklog = StockLog.objects.all().order_by("-id")
#     return render(request, "stockhistory.html", {"stocklog": datastocklog})


def stocklogs_view(request):
    datastocklog = StockLog.objects.all().order_by("-id")[:50]  # last 50 logs

    chart_labels = [log.timestamp.strftime("%Y-%m-%d %H:%M") for log in datastocklog]
    open_prices = [log.open_price for log in datastocklog]
    close_prices = [log.result for log in datastocklog]
    volumes = [log.volume for log in datastocklog]
    low_prices = [log.low_price for log in datastocklog]

    return render(request, "stockhistory.html", {
        "stocklog": datastocklog,
        "chart_labels": json.dumps(chart_labels, cls=DjangoJSONEncoder),
        "open_prices": json.dumps(open_prices, cls=DjangoJSONEncoder),
        "close_prices": json.dumps(close_prices, cls=DjangoJSONEncoder),
        "low_prices": json.dumps(low_prices, cls=DjangoJSONEncoder),
        "volumes": json.dumps(volumes, cls=DjangoJSONEncoder),
    })
    
    
    
    #===================== BEFORE CODE =================================

import sqlite3
import os
from django.shortcuts import render, redirect
from django.contrib import messages

# Path for custom DB
DB_PATH = os.path.join(os.path.dirname(__file__), "users.db")

# Initialize DB
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()


# ---------------- SIGNUP ----------------
def signup_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
            conn.commit()
            messages.success(request, "Account created successfully! Please login.")
            return redirect("login")
        except sqlite3.IntegrityError:
            messages.error(request, "Username already exists!")
        finally:
            conn.close()

    return render(request, "signup.html")


# ---------------- LOGIN ----------------
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        user = cursor.fetchone()
        conn.close()

        if user:
            request.session["username"] = username  # save in session
            return redirect("home")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "login.html")


# ---------------- HOME ----------------
# def home(request):
#     username = request.session.get("username", None)
    
#     if not username:
#         return redirect("login")

#     companies = ["ADBL", "BPCL", "CHCL", "EBL", "NABIL", "NBL", "NMB", "SCB", "SHL"]

#     return render(request, "home.html", {
#         "username": username,
#         "companies": companies
#     })
    
    


# ---------------- CHANGE PASSWORD ----------------


# def change_password(request):
#     username = request.session.get("username")  # fetch from session

#     if request.method == "POST":
#         new_password = request.POST.get("new_password")
#         if username and new_password:
#             conn = sqlite3.connect(DB_PATH)
#             cursor = conn.cursor()
#             cursor.execute("UPDATE users SET password=? WHERE username=?", (new_password, username))
#             conn.commit()
#             conn.close()
#             messages.success(request, "Password updated successfully!")
#             return redirect("home")

#     return render(request, "change_password.html", {"username": username})

import sqlite3
from django.conf import settings
from django.shortcuts import render, redirect
from django.contrib import messages


DB_PATH = os.path.join(os.path.dirname(__file__), "users.db")

def change_password(request):
    if request.method == "POST":
        username = request.session.get("username")  # logged-in user
        old_password = request.POST.get("old_password")
        new_password = request.POST.get("new_password")

        if not username:
            messages.error(request, "You must be logged in to change password.")
            return redirect("login")

        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        # Verify old password
        cursor.execute("SELECT password FROM users WHERE username=?", (username,))
        row = cursor.fetchone()

        if row and row[0] == old_password:
            # Update password
            cursor.execute("UPDATE users SET password=? WHERE username=?", (new_password, username))
            conn.commit()
            conn.close()

            messages.success(request, "✅ Password updated successfully.")
            return redirect("login")  # after change, force re-login
        else:
            conn.close()
            messages.error(request, "❌ Old password is incorrect. Password not updated.")

    return render(request, "change_password.html", {"username": request.session.get("username")})


# ---------------- LOGOUT ----------------
def logout_view(request):
    try:
        del request.session["username"]
    except KeyError:
        pass
    return redirect("login")


# ---------------- STOCK LOGS ----------------
# def stocklogs_view(request):
#     return render(request, "stocklogs.html")

def stocklogs_view(request):
    datastocklog = StockLog.objects.all()
    return render(request, "stockhistory.html", {"stocklog": datastocklog})



import sqlite3
from django.conf import settings
from django.shortcuts import redirect
from django.contrib import messages

DB_PATH = os.path.join(os.path.dirname(__file__), "users.db")

def delete_account(request):
    if request.method == "POST":
        username = request.session.get("username")  

        if username:
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()
            cursor.execute("DELETE FROM users WHERE username = ?", (username,))
            conn.commit()
            conn.close()

            request.session.flush()
            messages.success(request, "Your account has been deleted successfully.")
            return redirect("login")
        else:
            messages.error(request, "No user is logged in.")
            return redirect("login")

    return redirect("home")
    
# from django.shortcuts import render

# def stocklogs_view(request):
#     return render(request, "stocklogs.html")