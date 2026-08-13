incident_log = []
next_id = 1

def show_menu():
    print("\n=== STUDENT INCIDENT REPORT MANAGEMENT SYSTEM ===")
    print("1. Submit a new report")
    print("2. Review all submitted reports")
    print("3. Update report status")
    print("4. Count reports by status")
    print("5. Exit")

def submit_report():
    global next_id
    print("\n=== SUBMIT NEW REPORT ===")
    
    submitter = input("Enter reporter name: ")
    issue_type = input("Enter incident type (lost id / room issue / lab equipment damage / bullying): ")
    urgency = input("Enter priority (low / medium / high): ")
    details = input("Enter incident description: ")
    has_proof = input("Is there evidence attached? (yes/no): ")
    
    proof_status = True if has_proof.lower() == "yes" else False
    
    new_entry = {
        "id": next_id,
        "submitter": submitter,
        "issue_type": issue_type,
        "urgency": urgency,
        "details": details,
        "proof": proof_status,
        "state": "For Review"
    }
    
    incident_log.append(new_entry)
    print("Report submitted successfully.")
    print(f"Assigned Report ID: {next_id}")
    print(f"Current Status: {new_entry['state']}")
    next_id += 1

def review_reports():
    print("\n=== ALL SUBMITTED REPORTS ===")
    if not incident_log:
        print("No reports found.")
        return
    
    for entry in incident_log:
        print(f"Report ID: {entry['id']}")
        print(f"Reporter Name: {entry['submitter']}")
        print(f"Incident Type: {entry['issue_type']}")
        print(f"Priority: {entry['urgency']}")
        print(f"Description: {entry['details']}")
        print(f"Evidence Attached: {entry['proof']}")
        print(f"Current Status: {entry['state']}")
        print()

def update_state():
    review_reports()
    try:
        target_id = int(input("Enter Report ID to update: "))
    except ValueError:
        print("Invalid ID.")
        return
    
    for entry in incident_log:
        if entry["id"] == target_id:
            print(f"Current Status: {entry['state']}")
            print("Allowed New Status: On Progress, For Review, Completed, Rejected, Needs Revision")
            new_state = input("Enter new status: ")
            entry["state"] = new_state
            print("Status updated successfully.")
            print(f"New Status: {entry['state']}")
            return
    print("Report ID not found.")

def count_by_state():
    print("\n=== REPORT STATUS COUNTS ===")
    status_tracker = {}
    for entry in incident_log:
        current_state = entry["state"]
        status_tracker[current_state] = status_tracker.get(current_state, 0) + 1
    
    if not status_tracker:
        print("No reports found.")
    else:
        for state, total in status_tracker.items():
            print(f"{state}: {total}")

def main():
    while True:
        show_menu()
        option = input("Enter your choice: ")
        
        if option == "1":
            submit_report()
        elif option == "2":
            review_reports()
        elif option == "3":
            update_state()
        elif option == "4":
            count_by_state()
        elif option == "5":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
 