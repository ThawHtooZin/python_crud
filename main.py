import tkinter as tk
import controller.controller as controller
from tkinter import ttk, messagebox
from datetime import datetime

window = tk.Tk()
window.title("Funding Records")
window.geometry("800x600")
window.configure(bg='#f5f5f5')

# Create main frame
main_frame = tk.Frame(window, bg='#f5f5f5')
main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

# Create header frame with title and button
header_frame = tk.Frame(main_frame, bg='#f5f5f5')
header_frame.pack(fill=tk.X, pady=(0, 20))

# Title
title_label = tk.Label(header_frame, text="Funding Records", 
                      font=('Arial', 24, 'bold'), 
                      fg='#333333', 
                      bg='#f5f5f5')
title_label.pack(side=tk.LEFT)

# Add Funding button
def on_add_funding():
    open_add_funding_popup()

def open_add_funding_popup():
    # Create popup window
    popup = tk.Toplevel(window)
    popup.title("Add Funding")
    popup.geometry("450x500")
    popup.configure(bg='#f5f5f5')
    popup.resizable(False, False)
    
    # Center the popup
    popup.transient(window)
    popup.grab_set()
    
    # Center the popup on screen
    popup.update_idletasks()
    x = (popup.winfo_screenwidth() // 2) - (450 // 2)
    y = (popup.winfo_screenheight() // 2) - (500 // 2)
    popup.geometry(f"450x500+{x}+{y}")
    
    # Main frame
    main_frame = tk.Frame(popup, bg='#f5f5f5')
    main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
    
    # Title
    title_label = tk.Label(main_frame, text="Add New Funding", 
                          font=('Arial', 18, 'bold'), 
                          fg='#333333', 
                          bg='#f5f5f5')
    title_label.pack(pady=(0, 20))
    
    # Form frame
    form_frame = tk.Frame(main_frame, bg='white', relief=tk.FLAT, bd=1)
    form_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    # Form fields
    fields_frame = tk.Frame(form_frame, bg='white')
    fields_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
    
    # Name field
    tk.Label(fields_frame, text="Name:", font=('Arial', 11, 'bold'), bg='white', fg='#333333').pack(anchor='w', pady=(0, 5))
    name_entry = tk.Entry(fields_frame, font=('Arial', 11), relief=tk.FLAT, bd=1, highlightthickness=1)
    name_entry.pack(fill=tk.X, pady=(0, 15))
    
    # Class field
    tk.Label(fields_frame, text="Class:", font=('Arial', 11, 'bold'), bg='white', fg='#333333').pack(anchor='w', pady=(0, 5))
    class_entry = tk.Entry(fields_frame, font=('Arial', 11), relief=tk.FLAT, bd=1, highlightthickness=1)
    class_entry.pack(fill=tk.X, pady=(0, 15))
    
    # Amount field
    tk.Label(fields_frame, text="Amount:", font=('Arial', 11, 'bold'), bg='white', fg='#333333').pack(anchor='w', pady=(0, 5))
    amount_entry = tk.Entry(fields_frame, font=('Arial', 11), relief=tk.FLAT, bd=1, highlightthickness=1)
    amount_entry.pack(fill=tk.X, pady=(0, 15))
    
    # Payment Type field
    tk.Label(fields_frame, text="Payment Type:", font=('Arial', 11, 'bold'), bg='white', fg='#333333').pack(anchor='w', pady=(0, 5))
    payment_combo = ttk.Combobox(fields_frame, font=('Arial', 11), values=['Cash', 'Digital', 'Card'], state='readonly')
    payment_combo.pack(fill=tk.X, pady=(0, 15))
    
    # Date field
    tk.Label(fields_frame, text="Date:", font=('Arial', 11, 'bold'), bg='white', fg='#333333').pack(anchor='w', pady=(0, 5))
    
    # Date frame for entry and button
    date_frame = tk.Frame(fields_frame, bg='white')
    date_frame.pack(fill=tk.X, pady=(0, 20))
    
    date_entry = tk.Entry(date_frame, font=('Arial', 11), relief=tk.FLAT, bd=1, highlightthickness=1)
    date_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
    
    def choose_date():
        # Simple date picker - just set today's date
        today = datetime.now()
        date_str = today.strftime("%Y-%m-%d")
        date_entry.delete(0, tk.END)
        date_entry.insert(0, date_str)
    
    date_button = tk.Button(date_frame, text="📅", command=choose_date,
                           bg='#e9ecef', fg='#333333', font=('Arial', 10),
                           relief=tk.FLAT, bd=1, padx=8, pady=2, cursor='hand2')
    date_button.pack(side=tk.RIGHT)
    
    # Buttons frame
    buttons_frame = tk.Frame(form_frame, bg='white')
    buttons_frame.pack(fill=tk.X, padx=20, pady=(0, 20))
    
    def submit_funding():
        # Get form data
        name = name_entry.get().strip()
        class_val = class_entry.get().strip()
        amount = amount_entry.get().strip()
        payment_type = payment_combo.get()
        date = date_entry.get().strip()
        
        # Validation
        if not name or not class_val or not amount or not payment_type or not date:
            tk.messagebox.showerror("Error", "All fields are required!")
            return
        
        # Add funding using controller
        result = controller.add_funding(name, class_val, amount, payment_type, date)
        
        if result == "success" or "success" in str(result).lower():
            tk.messagebox.showinfo("Success", "Funding added successfully!")
            popup.destroy()
            reload_table()  # Refresh the main table
        else:
            tk.messagebox.showerror("Error", f"Failed to add funding: {result}")
    
    def cancel_funding():
        popup.destroy()
    
    # Submit button
    submit_btn = tk.Button(buttons_frame, text="Add Funding", 
                          command=submit_funding,
                          bg='#28a745', 
                          fg='black',
                          font=('Arial', 11, 'bold'),
                          relief=tk.FLAT,
                          padx=20,
                          pady=8,
                          cursor='hand2')
    submit_btn.pack(side=tk.RIGHT, padx=(10, 0))
    
    # Cancel button
    cancel_btn = tk.Button(buttons_frame, text="Cancel", 
                          command=cancel_funding,
                          bg='#6c757d', 
                          fg='black',
                          font=('Arial', 11, 'bold'),
                          relief=tk.FLAT,
                          padx=20,
                          pady=8,
                          cursor='hand2')
    cancel_btn.pack(side=tk.RIGHT)

def reload_table():
    # Clear existing data
    for item in tree.get_children():
        tree.delete(item)
    
    # Reload data from controller
    data = controller.view_funding()
    for row in data:
        tree.insert("", "end", values=row)

add_button = tk.Button(header_frame, text="+ Add Funding", 
                      command=on_add_funding,
                      bg='#e9ecef', 
                      fg='black',
                      font=('Arial', 12, 'bold'),
                      relief=tk.RAISED,
                      bd=2,
                      highlightbackground='#6c757d',
                      highlightcolor='#6c757d',
                      padx=20,
                      pady=8,
                      cursor='hand2',
                      activebackground='#dee2e6',
                      activeforeground='black')

reload_button = tk.Button(header_frame, text="🔄 Reload", 
                         command=reload_table,
                         bg='#f8f9fa', 
                         fg='black',
                         font=('Arial', 11, 'bold'),
                         relief=tk.RAISED,
                         bd=2,
                         highlightbackground='#6c757d',
                         highlightcolor='#6c757d',
                         padx=15,
                         pady=8,
                         cursor='hand2',
                         activebackground='#e9ecef',
                         activeforeground='black')

add_button.pack(side=tk.RIGHT)
reload_button.pack(side=tk.RIGHT, padx=(0, 10))

# Create table frame
table_frame = tk.Frame(main_frame, bg='white', relief=tk.FLAT, bd=1)
table_frame.pack(fill=tk.BOTH, expand=True)

# Create Treeview with updated columns
tree = ttk.Treeview(table_frame, columns=("ID", "Name", "Class", "Amount", "Payment Type", "Date"), show='headings')
tree.heading("ID", text="ID", anchor=tk.W)
tree.heading("Name", text="Name", anchor=tk.W)
tree.heading("Class", text="Class", anchor=tk.W)
tree.heading("Amount", text="Amount", anchor=tk.W)
tree.heading("Payment Type", text="Payment Type", anchor=tk.W)
tree.heading("Date", text="Date", anchor=tk.W)

# Configure column widths
tree.column("ID", width=50)
tree.column("Name", width=150)
tree.column("Class", width=100)
tree.column("Amount", width=120)
tree.column("Payment Type", width=150)
tree.column("Date", width=120)

# Style the treeview
style = ttk.Style()
style.theme_use('clam')
style.configure("Treeview", 
                background="white",
                foreground="#333333",
                fieldbackground="white",
                font=('Arial', 11))
style.configure("Treeview.Heading", 
                background="#e9ecef",
                foreground="#333333",
                font=('Arial', 11, 'bold'))

# Load initial data
reload_table()

tree.pack(fill=tk.BOTH, expand=True)


window.mainloop()