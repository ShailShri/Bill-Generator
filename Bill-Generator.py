import tkinter as tk
from tkinter import messagebox

# Store all items
items = []

def add_item():
    name = entry_item.get()
    try:
        qty = int(entry_qty.get())
        price = float(entry_price.get())
    except ValueError:
        messagebox.showerror("Input Error", "❌ Quantity must be a number and Price must be a valid amount.")
        return
    
    if not name:
        messagebox.showerror("Input Error", "❌ Please enter an item name.")
        return
    
    total = qty * price
    items.append({"name": name, "qty": qty, "price": price, "total": total})
    
    listbox.insert(tk.END, f"{name} - {qty} x ₹{price} = ₹{total}")
    entry_item.delete(0, tk.END)
    entry_qty.delete(0, tk.END)
    entry_price.delete(0, tk.END)

def generate_bill():
    if not items:
        messagebox.showerror("Empty Bill", "❌ No items added to bill!")
        return
    
    customer = entry_customer.get()
    if not customer:
        customer = "Unknown Customer"
    
    grand_total = sum(item["total"] for item in items)
    
    receipt = f"""
    🧾 SHOP BILL RECEIPT 🧾
    ----------------------------
    Customer : {customer}
    ----------------------------
    Items:
    """
    for item in items:
        receipt += f"\n{item['name']} - {item['qty']} x ₹{item['price']} = ₹{item['total']}"
    
    receipt += f"\n----------------------------\nTotal Amount : ₹{grand_total}\n----------------------------"
    
    messagebox.showinfo("Bill Receipt", receipt)

def clear_all():
    global items
    items = []
    listbox.delete(0, tk.END)
    entry_customer.delete(0, tk.END)

# GUI
root = tk.Tk()
root.title("Bill Generator")
root.geometry("400x500")

tk.Label(root, text="🧾 Bill Generator", font=("Arial", 16, "bold")).pack(pady=10)

tk.Label(root, text="Customer Name:").pack()
entry_customer = tk.Entry(root)
entry_customer.pack()

tk.Label(root, text="Item Name:").pack()
entry_item = tk.Entry(root)
entry_item.pack()

tk.Label(root, text="Quantity:").pack()
entry_qty = tk.Entry(root)
entry_qty.pack()

tk.Label(root, text="Price (₹):").pack()
entry_price = tk.Entry(root)
entry_price.pack()

tk.Button(root, text="Add Item", command=add_item).pack(pady=5)

listbox = tk.Listbox(root, width=40, height=10)
listbox.pack(pady=10)

tk.Button(root, text="Generate Bill", command=generate_bill).pack(pady=5)
tk.Button(root, text="Clear All", command=clear_all).pack(pady=5)
tk.Button(root, text="Exit", command=root.quit).pack(pady=10)

root.mainloop()
