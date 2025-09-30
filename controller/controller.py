import database.database as db

def view_funding():
    data = db.view("funding")
    return data

def add_funding(name, class_name, amount, payment_type, date):
    data = {
        "name": name,
        "class": class_name,
        "amount": amount,
        "payment_type": payment_type,
        "date": date
    }
    
    # Validation
    if not name:
        return "Name is required"
    if not class_name:
        return "Class is required"
    if not amount:
        return "Amount is required"
    if not payment_type:
        return "Payment type is required"
    if not date:
        return "Date is required"
    
    data = db.add("funding", data)
    return data