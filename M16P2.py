# Module 16 Problem 2 - Concert Ticket Calculator with File Output
# Based on Module 6 Problem 4

import tkinter as tk
import os

# Determine the ticket price based on the quantity entered.
def get_ticket_price(quantity):
    if quantity >= 25:
        price = 50.00
    elif quantity >= 10:
        price = 60.00
    elif quantity >= 5:
        price = 70.00
    else:
        price = 75.00
    return price

# Read the quantity, calculate, display and save the results.
def calculate():
    status_label.config(text="")
    try:
        quantity = int(quantity_entry.get())
        if quantity <= 0:
            result_label.config(text="Enter a positive number of tickets.")
            return
    except ValueError:
        result_label.config(text="Enter a whole number of tickets.")
        return

    price = get_ticket_price(quantity)
    total = quantity * price
    results = (f"{'Number of tickets:':<20}{quantity:>12}\n"
               f"{'Price per ticket:':<20}{price:>12.2f}\n"
               f"{'Total cost:':<20}{total:>12.2f}")
    result_label.config(text=results)

    # Append the results. The file is created if it does not exist.
    file_name = os.path.join(os.path.dirname(__file__), "TicketResults.txt")
    try:
        with open(file_name, "a") as output_file:
            output_file.write(results + "\n\n")
        status_label.config(text="Results saved to TicketResults.txt")
    except OSError:
        status_label.config(text="Unable to save results.")

# Create the window and its input, button and output widgets.
window = tk.Tk()
window.title("M16P2 - Concert Tickets")

tk.Label(window, text="Concert Ticket Calculator",
         font=("Arial", 16, "bold")).pack(pady=10)
tk.Label(window, text="Enter number of tickets:").pack()
quantity_entry = tk.Entry(window, width=15, justify="center")
quantity_entry.pack(pady=5)

calculate_button = tk.Button(window, text="Calculate and Save", command=calculate)
calculate_button.pack(pady=8)
result_label = tk.Label(window, text="Enter a quantity to calculate.",
                        font=("Courier", 12), justify="left",
                        width=40, height=5)
result_label.pack(padx=15, pady=10)

status_label = tk.Label(window, text="")
status_label.pack(pady=5)

window.mainloop()
