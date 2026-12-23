# ============================================================
# AUTOCARE - VEHICLE SERVICE AND MAINTENANCE MANAGEMENT SYSTEM
# Python for Computational Problem Solving - PES University
#
# TEAM DIVISION
# PERSON 1 : VEHICLE MANAGEMENT
# PERSON 2 : SERVICE MANAGEMENT
# PERSON 3 : SERVICE ANALYTICS
# PERSON 4 : FILE HANDLING, BILLING AND REPORTS
#
# Concepts used:
# input(), print(), variables, if-elif-else, loops,
# functions, lists, dictionaries, strings, CSV and JSON.
# ============================================================

import csv
import json


# -------------------- COMMON DATA -----------------------------

vehicles = []       # Each vehicle is stored as a dictionary
services = []       # Each service is stored as a dictionary
billing = []        # Each bill is stored as a dictionary


# ============================================================
# PERSON 1 - VEHICLE MANAGEMENT
# ============================================================

def add_vehicle():
    print("\n--- ADD VEHICLE ---")

    vehicle_id = input("Enter Vehicle ID: ")
    registration = input("Enter Registration Number: ")

    # Check whether the ID or registration number already exists.
    for v in vehicles:
        if v["Vehicle ID"] == vehicle_id:
            print("Vehicle ID already exists.")
            return
        if v["Registration Number"] == registration:
            print("Registration number already exists.")
            return

    model = input("Enter Model: ")
    brand = input("Enter Brand: ")
    owner = input("Enter Owner Name: ")

    vehicle = {
        "Vehicle ID": vehicle_id,
        "Registration Number": registration,
        "Model": model,
        "Brand": brand,
        "Owner Name": owner
    }

    vehicles.append(vehicle)
    print("Vehicle added successfully.")


def display_vehicles():
    print("\n--- ALL REGISTERED VEHICLES ---")

    if len(vehicles) == 0:
        print("No vehicles registered.")
    else:
        for v in vehicles:
            print("----------------------------")
            print("Vehicle ID:", v["Vehicle ID"])
            print("Registration:", v["Registration Number"])
            print("Model:", v["Model"])
            print("Brand:", v["Brand"])
            print("Owner:", v["Owner Name"])


def search_vehicle():
    print("\n--- SEARCH VEHICLE ---")
    search_id = input("Enter Vehicle ID or Registration Number: ")
    found = False

    for v in vehicles:
        if (v["Vehicle ID"] == search_id or
                v["Registration Number"] == search_id):
            print(v)
            found = True

    if found == False:
        print("Vehicle not found.")


def update_vehicle():
    print("\n--- UPDATE VEHICLE ---")
    vehicle_id = input("Enter Vehicle ID: ")
    found = False

    for v in vehicles:
        if v["Vehicle ID"] == vehicle_id:
            found = True
            print("1. Update Registration Number")
            print("2. Update Model")
            print("3. Update Brand")
            print("4. Update Owner Name")

            choice = input("Enter choice: ")

            if choice == "1":
                v["Registration Number"] = input("New registration number: ")
            elif choice == "2":
                v["Model"] = input("New model: ")
            elif choice == "3":
                v["Brand"] = input("New brand: ")
            elif choice == "4":
                v["Owner Name"] = input("New owner name: ")
            else:
                print("Invalid choice.")
                return

            print("Vehicle updated successfully.")
            break

    if found == False:
        print("Vehicle not found.")


def delete_vehicle():
    print("\n--- DELETE VEHICLE ---")
    vehicle_id = input("Enter Vehicle ID: ")

    # Do not delete a vehicle if it has service history.
    for s in services:
        if s["Vehicle ID"] == vehicle_id:
            print("Cannot delete vehicle because service history exists.")
            return

    for v in vehicles:
        if v["Vehicle ID"] == vehicle_id:
            vehicles.remove(v)
            print("Vehicle deleted.")
            return

    print("Vehicle not found.")


def owner_wise_details():
    print("\n--- OWNER-WISE VEHICLES ---")
    owner = input("Enter Owner Name: ")
    found = False

    for v in vehicles:
        if v["Owner Name"].lower() == owner.lower():
            print(v)
            found = True

    if found == False:
        print("No vehicles found for this owner.")


def vehicle_menu():
    while True:
        print("\n===== VEHICLE MANAGEMENT =====")
        print("1. Add Vehicle")
        print("2. Display All Vehicles")
        print("3. Search Vehicle")
        print("4. Update Vehicle")
        print("5. Delete Vehicle")
        print("6. Owner-wise Vehicle Details")
        print("7. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            add_vehicle()
        elif choice == "2":
            display_vehicles()
        elif choice == "3":
            search_vehicle()
        elif choice == "4":
            update_vehicle()
        elif choice == "5":
            delete_vehicle()
        elif choice == "6":
            owner_wise_details()
        elif choice == "7":
            break
        else:
            print("Invalid choice.")


# ============================================================
# PERSON 2 - SERVICE MANAGEMENT
# ============================================================

def add_service():
    print("\n--- ADD SERVICE RECORD ---")
    vehicle_id = input("Enter Vehicle ID: ")

    # Check whether the vehicle is registered.
    vehicle_found = False
    for v in vehicles:
        if v["Vehicle ID"] == vehicle_id:
            vehicle_found = True

    if vehicle_found == False:
        print("Vehicle is not registered.")
        return

    service_id = "S" + str(len(services) + 1)
    service_type = input("Enter Service Type: ")
    service_date = input("Enter Service Date (DD-MM-YYYY): ")
    cost = float(input("Enter Service Cost: "))
    status = "Pending"
    due_date = input("Enter Next Service Due Date (DD-MM-YYYY): ")

    service = {
        "Service ID": service_id,
        "Vehicle ID": vehicle_id,
        "Service Type": service_type,
        "Date": service_date,
        "Cost": cost,
        "Status": status,
        "Next Service Due": due_date
    }

    services.append(service)
    print("Service record added. Service ID:", service_id)


def schedule_appointment():
    print("\n--- SCHEDULE APPOINTMENT ---")
    vehicle_id = input("Enter Vehicle ID: ")

    vehicle_found = False
    for v in vehicles:
        if v["Vehicle ID"] == vehicle_id:
            vehicle_found = True

    if vehicle_found == False:
        print("Vehicle is not registered.")
        return

    appointment_date = input("Enter Appointment Date (DD-MM-YYYY): ")
    appointment_time = input("Enter Appointment Time: ")

    # Check for another pending appointment for the same vehicle and time.
    for s in services:
        if (s["Vehicle ID"] == vehicle_id and
                s["Date"] == appointment_date and
                s.get("Time", "") == appointment_time and
                s["Status"] == "Pending"):
            print("Appointment already exists for this vehicle and time.")
            return

    service_id = "S" + str(len(services) + 1)

    service = {
        "Service ID": service_id,
        "Vehicle ID": vehicle_id,
        "Service Type": "Appointment",
        "Date": appointment_date,
        "Time": appointment_time,
        "Cost": 0,
        "Status": "Pending",
        "Next Service Due": ""
    }

    services.append(service)
    print("Appointment scheduled successfully.")


def update_service_status():
    print("\n--- UPDATE SERVICE STATUS ---")
    service_id = input("Enter Service ID: ")

    for s in services:
        if s["Service ID"] == service_id:
            print("Current Status:", s["Status"])
            print("1. Pending")
            print("2. Ongoing")
            print("3. Completed")
            print("4. Cancelled")

            choice = input("Enter new status: ")

            if choice == "1":
                s["Status"] = "Pending"
            elif choice == "2":
                s["Status"] = "Ongoing"
            elif choice == "3":
                s["Status"] = "Completed"
                s["Cost"] = float(input("Enter final service cost: "))

                # Create a billing record when service is completed.
                bill = {
                    "Service ID": s["Service ID"],
                    "Vehicle ID": s["Vehicle ID"],
                    "Amount": s["Cost"],
                    "Date": s["Date"]
                }
                billing.append(bill)

            elif choice == "4":
                s["Status"] = "Cancelled"
            else:
                print("Invalid choice.")
                return

            print("Service status updated.")
            return

    print("Service ID not found.")


def display_service_history():
    print("\n--- SERVICE HISTORY ---")
    vehicle_id = input("Enter Vehicle ID: ")
    found = False

    for s in services:
        if s["Vehicle ID"] == vehicle_id:
            print(s)
            found = True

    if found == False:
        print("No service history found.")


def total_vehicle_cost():
    print("\n--- TOTAL MAINTENANCE COST ---")
    vehicle_id = input("Enter Vehicle ID: ")
    total = 0
    found = False

    for s in services:
        if s["Vehicle ID"] == vehicle_id and s["Status"] == "Completed":
            total = total + s["Cost"]
            found = True

    if found:
        print("Total Maintenance Cost: Rs.", total)
    else:
        print("No completed services found.")


def vehicles_due_for_service():
    print("\n--- VEHICLES DUE FOR SERVICE ---")
    today = input("Enter today's date (DD-MM-YYYY): ")
    today_parts = today.split("-")

    # Convert the entered date into year, month and day.
    today_day = int(today_parts[0])
    today_month = int(today_parts[1])
    today_year = int(today_parts[2])

    found = False

    for s in services:
        due = s["Next Service Due"]

        if due != "":
            due_parts = due.split("-")
            due_day = int(due_parts[0])
            due_month = int(due_parts[1])
            due_year = int(due_parts[2])

            # Compare year first, then month, then day.
            if (due_year < today_year or
                (due_year == today_year and due_month < today_month) or
                (due_year == today_year and due_month == today_month
                 and due_day <= today_day)):

                print("Vehicle ID:", s["Vehicle ID"],
                      "| Due Date:", due)
                found = True

    if found == False:
        print("No vehicles are due for service.")


def service_menu():
    while True:
        print("\n===== SERVICE MANAGEMENT =====")
        print("1. Add Service Record")
        print("2. Schedule Appointment")
        print("3. Update Service Status")
        print("4. Display Service History")
        print("5. Total Maintenance Cost per Vehicle")
        print("6. Vehicles Due for Next Service")
        print("7. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            add_service()
        elif choice == "2":
            schedule_appointment()
        elif choice == "3":
            update_service_status()
        elif choice == "4":
            display_service_history()
        elif choice == "5":
            total_vehicle_cost()
        elif choice == "6":
            vehicles_due_for_service()
        elif choice == "7":
            break
        else:
            print("Invalid choice.")


# ============================================================
# PERSON 3 - SERVICE ANALYTICS
# ============================================================

def top_three_models():
    print("\n--- TOP 3 FREQUENTLY SERVICED MODELS ---")
    model_count = {}

    # Count service records for each vehicle model.
    for s in services:
        if s["Status"] != "Cancelled":
            for v in vehicles:
                if v["Vehicle ID"] == s["Vehicle ID"]:
                    model = v["Model"]

                    if model in model_count:
                        model_count[model] = model_count[model] + 1
                    else:
                        model_count[model] = 1

    if len(model_count) == 0:
        print("No service data available.")
        return

    # Find the highest count three times.
    for i in range(3):
        highest_model = ""
        highest_count = 0

        for model in model_count:
            if model_count[model] > highest_count:
                highest_count = model_count[model]
                highest_model = model

        if highest_model != "":
            print(highest_model, ":", highest_count, "services")
            del model_count[highest_model]


def total_revenue():
    total = 0

    for s in services:
        if s["Status"] == "Completed":
            total = total + s["Cost"]

    print("Total Service Revenue: Rs.", total)


def popular_service_type():
    service_count = {}

    for s in services:
        if s["Status"] != "Cancelled" and s["Service Type"] != "Appointment":
            service_type = s["Service Type"]

            if service_type in service_count:
                service_count[service_type] = service_count[service_type] + 1
            else:
                service_count[service_type] = 1

    if len(service_count) == 0:
        print("No service data available.")
        return

    highest_type = ""
    highest_count = 0

    for service_type in service_count:
        if service_count[service_type] > highest_count:
            highest_count = service_count[service_type]
            highest_type = service_type

    print("Most Popular Service:", highest_type)
    print("Number of Services:", highest_count)


def average_service_cost():
    total = 0
    count = 0

    for s in services:
        if s["Status"] == "Completed":
            total = total + s["Cost"]
            count = count + 1

    if count == 0:
        print("No completed services.")
    else:
        average = total / count
        print("Average Service Cost: Rs.", average)


def brand_wise_statistics():
    brand_count = {}

    for s in services:
        if s["Status"] != "Cancelled":
            for v in vehicles:
                if v["Vehicle ID"] == s["Vehicle ID"]:
                    brand = v["Brand"]

                    if brand in brand_count:
                        brand_count[brand] = brand_count[brand] + 1
                    else:
                        brand_count[brand] = 1

    print("\n--- BRAND-WISE SERVICE STATISTICS ---")
    for brand in brand_count:
        print(brand, ":", brand_count[brand], "services")


def frequent_customers():
    customer_count = {}

    for s in services:
        if s["Status"] != "Cancelled":
            for v in vehicles:
                if v["Vehicle ID"] == s["Vehicle ID"]:
                    owner = v["Owner Name"]

                    if owner in customer_count:
                        customer_count[owner] = customer_count[owner] + 1
                    else:
                        customer_count[owner] = 1

    print("\n--- CUSTOMER SERVICE FREQUENCY ---")
    for owner in customer_count:
        print(owner, ":", customer_count[owner], "services")


def analytics_menu():
    while True:
        print("\n===== SERVICE ANALYTICS =====")
        print("1. Top 3 Frequently Serviced Models")
        print("2. Total Service Revenue")
        print("3. Most Popular Service Type")
        print("4. Average Service Cost")
        print("5. Brand-wise Service Statistics")
        print("6. Customers with Highest Service Frequency")
        print("7. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            top_three_models()
        elif choice == "2":
            total_revenue()
        elif choice == "3":
            popular_service_type()
        elif choice == "4":
            average_service_cost()
        elif choice == "5":
            brand_wise_statistics()
        elif choice == "6":
            frequent_customers()
        elif choice == "7":
            break
        else:
            print("Invalid choice.")


# ============================================================
# PERSON 4 - FILE HANDLING, BILLING AND REPORTS
# CSV and JSON concepts from the class slides.
# ============================================================

def save_data():
    # Save vehicle details in CSV using DictWriter.
    file = open("vehicles.csv", "w", newline="")
    fields = ["Vehicle ID", "Registration Number", "Model",
              "Brand", "Owner Name"]

    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(vehicles)
    file.close()

    # Save service details in JSON.
    file = open("services.json", "w")
    json.dump(services, file, indent=4)
    file.close()

    # Save billing details in CSV.
    file = open("billing.csv", "w", newline="")
    fields = ["Service ID", "Vehicle ID", "Amount", "Date"]

    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(billing)
    file.close()

    print("All data saved successfully.")


def load_data():
    # Load vehicle details from CSV.
    try:
        file = open("vehicles.csv", "r")
        reader = csv.DictReader(file)

        for row in reader:
            vehicles.append(row)

        file.close()
    except FileNotFoundError:
        print("Vehicle file not found. A new file will be created when saved.")

    # Load service details from JSON.
    try:
        file = open("services.json", "r")
        data = json.load(file)

        for s in data:
            services.append(s)

        file.close()
    except FileNotFoundError:
        print("Service file not found. A new file will be created when saved.")

    # Load billing details from CSV.
    try:
        file = open("billing.csv", "r")
        reader = csv.DictReader(file)

        for row in reader:
            row["Amount"] = float(row["Amount"])
            billing.append(row)

        file.close()
    except FileNotFoundError:
        print("Billing file not found. A new file will be created when saved.")

    print("Previous records loaded.")


def display_billing():
    print("\n--- BILLING RECORDS ---")

    if len(billing) == 0:
        print("No billing records.")
    else:
        for b in billing:
            print(b)


def monthly_report():
    print("\n--- MONTHLY SERVICE AND REVENUE REPORT ---")
    month = input("Enter month (MM): ")
    year = input("Enter year (YYYY): ")

    total = 0
    count = 0

    file = open("monthly_report.txt", "w")

    file.write("AUTOCARE MONTHLY REPORT\n")
    file.write("Month: " + month + "-" + year + "\n")
    file.write("-----------------------------\n")

    for s in services:
        date_parts = s["Date"].split("-")

        if len(date_parts) == 3:
            if date_parts[1] == month and date_parts[2] == year:
                if s["Status"] == "Completed":
                    total = total + s["Cost"]
                    count = count + 1

                    file.write("Service ID: " + s["Service ID"] + "\n")
                    file.write("Vehicle ID: " + s["Vehicle ID"] + "\n")
                    file.write("Service Type: " + s["Service Type"] + "\n")
                    file.write("Cost: " + str(s["Cost"]) + "\n")
                    file.write("-----------------------------\n")

    file.write("Total completed services: " + str(count) + "\n")
    file.write("Total revenue: Rs. " + str(total) + "\n")
    file.close()

    print("Monthly report created in monthly_report.txt")
    print("Completed Services:", count)
    print("Total Revenue: Rs.", total)


def reports_menu():
    while True:
        print("\n===== REPORTS AND DATA MANAGEMENT =====")
        print("1. Save All Records")
        print("2. Display Billing Records")
        print("3. Generate Monthly Report")
        print("4. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            save_data()
        elif choice == "2":
            display_billing()
        elif choice == "3":
            monthly_report()
        elif choice == "4":
            break
        else:
            print("Invalid choice.")


# ============================================================
# MAIN PROGRAM - ALL FOUR MEMBERS' PARTS ARE CONNECTED HERE
# ============================================================

load_data()

while True:
    print("\n====================================")
    print("       AUTOCARE MANAGEMENT SYSTEM")
    print("====================================")
    print("1. Vehicle Management")
    print("2. Service Management")
    print("3. Service Analytics")
    print("4. Reports and Data Management")
    print("5. Save and Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        vehicle_menu()
    elif choice == "2":
        service_menu()
    elif choice == "3":
        analytics_menu()
    elif choice == "4":
        reports_menu()
    elif choice == "5":
        save_data()
        print("Thank you for using AutoCare.")
        break
    else:
        print("Invalid choice. Try again.")
