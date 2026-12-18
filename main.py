from datetime import datetime

print("Welcome to TechDesk!")
print("Your IT Support Assistant")
print("--------------------------")

name = input("Enter your name: ").strip()

print("Hello, " + name + "!")
ticket_number = 1001

with open("tickets.txt", "r", encoding="utf-8") as file:
    for line in file:
        if line.startswith("Ticket ID: TD-"):
            number = int(line.strip().split("-")[-1])
            ticket_number = max(ticket_number, number + 1)


while True:
    print("\nIT Support Menu")
    print("1. Internet connection issues")
    print("2. Slow computer")
    print("3. Printer problems")
    print("4. Login issues")
    print("5. Create a support ticket")
    print("6. View support tickets")
    print("7. Update ticket status")
    print("8. Search for a ticket")
    print("9. Exit")

    choice = input("Select an option: ").strip()

    if choice == "1":
        print("Check your Wi-Fi connection.")
    elif choice == "2":
        print("Open Task Manager and check running applications.")
    elif choice == "3":
        print("Check the printer connection.")
    elif choice == "4":
        print("Check your username and password.")
    elif choice == "5":
        status = "Open"
        issue = input("Describe your IT issue: ").strip()
        priority = input("Enter priority (Low, Medium, High): ").strip().title()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        if priority not in ("Low", "Medium", "High"):
            priority = "Medium"

        print("\nSupport Ticket Created")
        print("Ticket ID: TD-" + str(ticket_number))
        print("Name:", name)
        print("Issue:", issue)
        print("Priority:", priority)
        print("Status:", status)
        print("Created:", timestamp)

        with open("tickets.txt", "a", encoding="utf-8") as file:
            file.write("Ticket ID: TD-" + str(ticket_number) + "\n")
            file.write("Name: " + name + "\n")
            file.write("Issue: " + issue + "\n")
            file.write("Priority: " + priority + "\n")
            file.write("Status: " + status + "\n")
            file.write("Created: " + timestamp + "\n")
            file.write("------------------\n")

        ticket_number += 1

    elif choice == "6":
        print("\nSaved Support Tickets:")
        
        with open("tickets.txt", "r", encoding="utf-8") as file:
            print(file.read())
        
    elif choice == "7":
        print("\nUpdate Ticket Status")
        ticket_id = input("Enter the Ticket ID to update (e.g., TD-1001): ").strip()
        new_status = input("Enter the new status (Open, In Progress, Resolved): ").strip().title()
        if new_status in ("Open", "In Progress", "Resolved"):
            with open("tickets.txt", "r", encoding="utf-8") as file:
                lines = file.readlines()
    
            found = False
            updated_lines = []
            matching = False

            for line in lines:
                if line.startswith("Ticket ID:"):
                    matching = line.strip() == "Ticket ID: " + ticket_id

                    if matching:
                        found = True
                        updated_lines.append(line)
                        updated_lines.append("Status: " + new_status + "\n")
                        continue

                if matching and line.startswith("Status:"):
                    continue

                updated_lines.append(line)

            if found:
                with open("tickets.txt", "w", encoding="utf-8") as file:
                    file.writelines(updated_lines)

                print("Ticket status updated successfully.")
            else:
                print("Ticket not found.")
        else:
            print("Invalid status.")

    elif choice == "8":
        print("\nSearch for a Ticket")
        search_id = input("Enter Ticket ID: ").strip().upper()

        with open("tickets.txt", "r", encoding="utf-8") as file:
            lines = file.readlines()

        found = False

        for line in lines:
            if line.startswith("Ticket ID:"):
                if found:
                    break

                found = line.strip() == "Ticket ID: " + search_id

            if found:
                print(line.strip())

        if not found:
            print("Ticket not found.")
    
    elif choice == "9":
        print("Thank you for using TechDesk!")
        break
   
    else:
        print("Invalid option. Please try again.")

