import datetime
import random
import json

category_keywords = {
    "Payment": ["payment", "transaction", "money"],
    "Account": ["login", "password", "account"],
    "Technical": ["bug", "error", "crash"],
    "Delivery": ["delivery", "shipping", "parcel"],
    "General": []
}

priority_keywords = {
    "High": ["urgent", "critical", "immediately", "asap", "emergency", "immediate"],
    "Medium": ["issue", "problem", "error"],
    "Low": []
}


def load_tickets():
    try: 
        with open("tickets.json", "r") as file:
            tickets = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        tickets = []

    return tickets


 


def save_tickets(tickets):

    with open("tickets.json", "w") as file:
        json.dump(tickets, file, indent=4)





 
def generate_ticket_id(): 
    current_datetime = datetime.datetime.now().strftime("TKT-%Y%m%d%H%M%S")
    random_number = str(random.randint(1000, 9999))
    return f"{current_datetime}-{random_number}"


 
def detect_category(description): 
    description = description.lower()

    for key, values in category_keywords.items():
        for value in values:
            if value in description:
                return key

    return "General"
            
 
def detect_priority(description): 
    description = description.lower()

    for key, values in priority_keywords.items():
        for value in values:
            if value in description:
                return key 
    return "Low"

            
 
def create_ticket():
    tickets = load_tickets()

    ticket = {}
    while True:
        customer_name = input("Enter customer name: ").strip()
        if customer_name and customer_name.replace(" ", "").isalpha():
            break
        print("Invalid name. Please enter a valid name using letters only.")

    while True:
        email = input("Enter email: ").strip().lower()
        if " " not in email and email.count("@") == 1 and email.endswith("@gmail.com") and len(email) > len("@gmail.com"):
            break
        print("Invalid email. Please enter a valid @gmail.com email address.")

    while True:
        description = input("Enter issue description: ").strip()
        if len(description) >= 5:
            break
        print("Invalid description. Please enter a proper issue description (at least 5 characters with letters).")
    category = detect_category(description)
    priority = detect_priority(description)
    ticket_id = generate_ticket_id()
    ticket["ticket_id"] = ticket_id
    ticket["customer_name"] = customer_name
    ticket["email"] = email
    ticket["description"] = description
    ticket["category"] = category
    ticket["priority"] = priority
    ticket["status"] = "Open"
    ticket["created_at"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    tickets.append(ticket)

    save_tickets(tickets)

    print(f"Ticket {ticket_id} created successfully.")




 
def view_all_tickets():
    tickets = load_tickets()

    
    if not tickets:
        print("No tickets found.")
        return
    for ticket in tickets:
        print(f"Ticket ID: {ticket['ticket_id']}")
        print(f"Customer Name: {ticket['customer_name']}")
        print(f"Email: {ticket['email']}")
        print(f"Description: {ticket['description']}")
        print(f"Category: {ticket['category']}")
        print(f"Priority: {ticket['priority']}")
        print(f"Status: {ticket['status']}")
        print(f"Created At: {ticket['created_at']}")
        print("------------------------------\n\n")



 
def search_ticket():
    tickets = load_tickets()

    ticket = None

    ticket_id = input("Enter ticket ID to search: ")
    ticket_id = ticket_id.strip()
    if not ticket_id:
        print("Ticket ID cannot be empty.")
        return
    if not ticket_id.startswith("TKT-"):
        print("Invalid ticket ID format. Ticket ID should start with 'TKT-'.")
        return
    for tkt in tickets:
            if tkt["ticket_id"] == ticket_id:
                ticket = tkt
                break
    if ticket:
        print(f"Ticket ID: {ticket['ticket_id']}")
        print(f"Customer Name: {ticket['customer_name']}")
        print(f"Email: {ticket['email']}")
        print(f"Description: {ticket['description']}")
        print(f"Category: {ticket['category']}")
        print(f"Priority: {ticket['priority']}")
        print(f"Status: {ticket['status']}")
        print(f"Created At: {ticket['created_at']}")
    else:
        print(f"No ticket found with ID {ticket_id}.") 

     
 
def filter_tickets(): 
    tickets = load_tickets()

    category = input("Enter category to filter (or leave blank): ")
    if category:
        category = category.strip().lower()
    else:
        category = None
    priority = input("Enter priority to filter (or leave blank): ")
    if priority:
        priority = priority.strip().lower()
    else:
        priority = None
    status = input("Enter status to filter (or leave blank): ")
    if status:
        status = status.strip().lower()
    else:
        status = None

    filtered_tickets = []
    for ticket in tickets:
        if (category is None or ticket["category"].lower() == category.lower()) and (priority is None or ticket["priority"].lower() == priority.lower()) and (status is None or ticket["status"].lower() == status.lower()):
            filtered_tickets.append(ticket)

    if filtered_tickets:
        for ticket in filtered_tickets:
            print(f"Ticket ID: {ticket['ticket_id']}")
            print(f"Customer Name: {ticket['customer_name']}")
            print(f"Email: {ticket['email']}")
            print(f"Description: {ticket['description']}")
            print(f"Category: {ticket['category']}")
            print(f"Priority: {ticket['priority']}")
            print(f"Status: {ticket['status']}")
            print(f"Created At: {ticket['created_at']}")
            print("------------------------------")
    else:
        print("No tickets found matching the criteria.")
     
 
def update_ticket_status(ticket_id):
    tickets = load_tickets() 

    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            new_status = input("Enter new status (Open, In progress, Closed): ")
            if new_status.lower() not in ["open", "in progress", "closed"]:
                print("Invalid status. Please enter a valid status.")
                return
            if new_status.lower() == "closed":
                ticket["status"] = "Closed"
            elif new_status.lower() == "in progress":
                ticket["status"] = "In progress"
            else:
                ticket["status"] = "Open"

            with open("tickets.json", "w") as file:
                json.dump(tickets, file, indent=4)

            print(f"Ticket {ticket_id} status updated to {new_status}.")
            return 
    print(f"No ticket found with ID {ticket_id}.")


def delete_ticket(tkt_id):
    tickets = load_tickets()

    ticket_id = tkt_id.strip()

    if not ticket_id:
        print("Ticket ID cannot be empty.")
        return

    if not ticket_id.startswith("TKT-"):
        print("Invalid ticket ID format. Ticket ID should start with 'TKT-'.")
        return


    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            tickets.remove(ticket)

            with open("tickets.json", "w") as file:
                json.dump(tickets, file, indent=4)
            print(f"Ticket {ticket_id} deleted successfully.")
            return 
    print(f"No ticket found with ID {ticket_id}.")
 
def show_statistics():
    tickets = load_tickets()


    stats ={} 
    open_tickets = 0
    resolved_tickets = 0
    high_priority_tickets = 0
    payment_tickets = 0
    account_tickets = 0
    technical_tickets = 0
    delivery_tickets = 0
    general_tickets = 0
    if not tickets:
        print("No tickets found.")
        return
    for ticket in tickets:
        if ticket["status"].lower() == "open":
            open_tickets += 1
        if ticket["status"].lower() == "closed":
            resolved_tickets += 1
        if ticket["priority"].lower() == "high":
            high_priority_tickets += 1
        if ticket["category"].lower() == "payment":
            payment_tickets += 1
        if ticket["category"].lower() == "account":
            account_tickets += 1
        if ticket["category"].lower() == "technical":
            technical_tickets += 1
        if ticket["category"].lower() == "delivery":
            delivery_tickets += 1
        if ticket["category"].lower() == "general":
            general_tickets += 1
    stats["open_tickets"] = open_tickets
    stats["resolved_tickets"] = resolved_tickets
    stats["high_priority_tickets"] = high_priority_tickets
    stats["payment_tickets"] = payment_tickets
    stats["account_tickets"] = account_tickets
    stats["technical_tickets"] = technical_tickets
    stats["delivery_tickets"] = delivery_tickets
    stats["general_tickets"] = general_tickets
    stats["total_tickets"] = len(tickets)

    for key, value in stats.items():
        print(f"{key.replace('_', ' ').title()}: {value}")
    print("\n\n")
    
 
def main(): 
    print("===============================")
    print("    SUPPORT TICKET SYSTEM ")
    print("===============================")

    while True:

        print("1. Create New Ticket")
        print("2. View All Tickets")
        print("3. Search Ticket")
        print("4. Filter Tickets")
        print("5. Update Ticket Status")
        print("6. Delete Ticket")
        print("7. View Ticket Statistics")
        print("8. Exit\n\n")
        print("Enter your choice: ")

        try:
            input_choice = int(input())
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 8.")
            continue

        if input_choice == 1:
            create_ticket()
            
        elif input_choice == 2:
            view_all_tickets()

        elif input_choice == 3:
            search_ticket()

        elif input_choice == 4:
            
            filter_tickets()


        elif input_choice == 5:
            ticket_id = input("Enter ticket ID to update status: ")
            update_ticket_status(ticket_id)

        elif input_choice == 6:
            ticket_id = input("Enter ticket ID to delete: ")
            delete_ticket(ticket_id)

        elif input_choice == 7:
            show_statistics()

        elif input_choice == 8:
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 8.")
