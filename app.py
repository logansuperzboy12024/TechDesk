from flask import Flask, render_template, redirect, url_for, request 
from datetime import datetime
import uuid
from pathlib import Path
app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 16 * 1024
Path("tickets.txt").touch(exist_ok=True)


@app.route("/")
def home():
    with open("tickets.txt", "r") as file:
        tickets = file.read()

    ticket_list = tickets.split("--------------------")

    ticket_list = [
        ticket.strip()
        for ticket in ticket_list
        if ticket.strip()
    ]
    total_tickets = len(ticket_list)
   
    open_tickets = sum(
        1 for ticket in ticket_list
        if "Status: Open" in ticket.splitlines()
    )

    in_progress_tickets = sum(
        1 for ticket in ticket_list
        if "Status: In Progress" in ticket.splitlines()
    )
    resolved_tickets = sum(
        1 for ticket in ticket_list
        if "Status: Resolved" in ticket.splitlines()
    )
    high_priority_tickets = sum(
        1 for ticket in ticket_list
        if "Priority: High" in ticket.splitlines()
    )
    resolution_rate = 0

    if total_tickets > 0:
        resolution_rate = round(
            (resolved_tickets / total_tickets) * 100, 1
        )
    return render_template(
        "index.html",
        tickets=ticket_list,
        total_tickets=total_tickets,
        open_tickets=open_tickets,
        in_progress_tickets=in_progress_tickets,
        resolved_tickets=resolved_tickets,
        high_priority_tickets=high_priority_tickets,
        resolution_rate=resolution_rate
    )

@app.route("/create_ticket", methods=["GET", "POST"])
def create_ticket():
    if request.method == "POST":
        employee = request.form.get("employee", "").strip()
        issue = request.form.get("issue", "").strip()
        priority = request.form.get("priority", "").strip()

        if not employee or not issue or not priority:
            return "All fields are required", 400

        valid_priorities = ["Low", "Medium", "High"]
     
        if priority not in valid_priorities:
            return "Invalid priority", 400

        if len(employee) > 100:
            return "Employee name is too long", 400

        if len(issue) > 1000:
            return "Issue description is too long", 400
       
        if any(char in employee or char in issue for char in ("\n", "\r", "--------------------")):
            return "Invalid characters in ticket information", 400

        ticket_id = "TD-" + uuid.uuid4().hex.upper()
        status = "Open"
        created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open("tickets.txt", "a") as file:
            file.write(f"Ticket ID: {ticket_id}\n")
            file.write(f"Employee: {employee}\n")
            file.write(f"Issue: {issue}\n")
            file.write(f"Priority: {priority}\n")
            file.write(f"Status: {status}\n")
            file.write(f"Created: {created_at}\n")
            file.write("--------------------\n")

        return "Ticket created successfully!"

    return render_template("create_ticket.html")

@app.route("/view_tickets")
def view_tickets():
    search = request.args.get("search", "")
    status = request.args.get("status", "")
    priority = request.args.get("priority", "")

    with open("tickets.txt", "r") as file:
        tickets = file.read()
      
        ticket_list = tickets.split("--------------------")
        ticket_list = [ticket.strip() for ticket in ticket_list if ticket.strip()]
       
        if search:
            ticket_list = [
                ticket for ticket in ticket_list
            if search.lower() in ticket.lower()
            ]

        if status:
            ticket_list = [
                ticket for ticket in ticket_list
                if f"Status: {status}" in ticket.splitlines()
            ]

        if priority:
            ticket_list = [
                ticket for ticket in ticket_list
                if f"Priority: {priority}" in ticket.splitlines()
            ]
   
    return render_template(
        "view_tickets.html",
        tickets=ticket_list,
        search=search,
        status=status,
        priority=priority
    )

@app.route("/update_ticket", methods=["POST"])
def update_ticket():
    ticket_id = request.form.get("ticket_id", "").strip()
    new_status = request.form.get("status", "").strip()

    if not ticket_id or not new_status:
        return "Ticket ID and status are required", 400
   
    valid_statuses = ["Open", "In Progress", "Resolved"]
    
    if new_status not in valid_statuses:
        return "Invalid ticket status", 400
   
    with open("tickets.txt", "r") as file:
        tickets = file.read()

    ticket_list = tickets.split("--------------------")
    found = False

    for i, ticket in enumerate(ticket_list):
        if f"Ticket ID: {ticket_id}" in ticket.splitlines():
            lines = ticket.splitlines()

            for j, line in enumerate(lines):
                if line.startswith("Status:"):
                    lines[j] = f"Status: {new_status}"
                    found = True
                    break

            ticket_list[i] = "\n".join(lines)
            break

    if not found:
        return "Ticket not found or missing status", 404

    with open("tickets.txt", "w") as file:
        file.write("\n--------------------\n".join(
        ticket.strip() for ticket in ticket_list
        if ticket.strip()
        ) + "\n--------------------\n")

    return redirect(url_for("view_tickets"))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
