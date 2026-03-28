import csv

def menu():
    print("\n--- Hostel Complaint Tracker ---")
    print("1. Add Complaint")
    print("2. View Complaints")
    print("3. Update Status")
    print("4. Exit")

while True:
    menu()
    choice = input("Enter your choice: ")

    # ADD COMPLAINT
    if choice == "1":
        name = input("Enter your name: ")
        issue = input("Enter your issue: ")

        # Generate ID
        with open("complaints.csv", "r") as file:
            reader = csv.reader(file)
            rows = list(reader)
            complaint_id = len(rows)

        # Save complaint
        with open("complaints.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([complaint_id, name, issue, "Pending"])

        print("Complaint added successfully! Your ID is:", complaint_id)

    # VIEW COMPLAINTS (SAFE VERSION)
    elif choice == "2":
        with open("complaints.csv", "r") as file:
            reader = csv.reader(file)
            next(reader, None)  # skip header safely

            print("\n--- Complaints List ---")
            for row in reader:
                if len(row) == 4:
                    print(f"ID: {row[0]} | Name: {row[1]} | Issue: {row[2]} | Status: {row[3]}")
                else:
                    print("Skipped invalid row:", row)

    # UPDATE STATUS
    elif choice == "3":
        complaint_id = input("Enter complaint ID to update: ")
        rows = []

        with open("complaints.csv", "r") as file:
            reader = csv.reader(file)
            rows = list(reader)

        found = False
        for row in rows:
            if len(row) == 4 and row[0] == complaint_id:
                row[3] = "Resolved"
                found = True

        with open("complaints.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(rows)

        if found:
            print("Status updated successfully!")
        else:
            print("Complaint ID not found!")

    # EXIT
    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Invalid choice! Please enter 1-4.")