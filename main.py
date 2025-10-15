from tkinter import *
from tkinter import ttk, messagebox
import requests

# -------------------- Currency Conversion Function --------------------
def dataget():
    try:
        from_currency = com1.get()
        to_currency = com2.get()
        amount = amount_entry.get()

        if not amount or not amount.replace('.', '', 1).isdigit():
            messagebox.showerror("Invalid Input", "Please enter a valid number!")
            return
        amount = float(amount)

        if not from_currency or not to_currency:
            messagebox.showwarning("Selection Error", "Please select both currencies!")
            return

        # Map currency names to ISO codes
        currency_codes = {
            "Indian Rupee": "INR",
            "US Dollar": "USD",
            "Euro": "EUR",
            "Pound Sterling": "GBP",
            "Japanese Yen": "JPY",
            "Chinese Yuan Renminbi": "CNY",
            "Canadian Dollar": "CAD",
            "Australian Dollar": "AUD",
            "Swiss Franc": "CHF",
            "Singapore Dollar": "SGD"
        }

        from_code = currency_codes.get(from_currency)
        to_code = currency_codes.get(to_currency)

        API_KEY = "745e51a586ce4124ba322fc1"
        url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/{from_code}"
        response = requests.get(url)

        if response.status_code != 200:
            messagebox.showerror("API Error", f"Failed to fetch data. Status code: {response.status_code}")
            return

        try:
            data = response.json()
        except Exception as e:
            messagebox.showerror("API Error", f"Failed to parse JSON:\n{e}")
            return

        if data.get("result") != "success":
            messagebox.showerror("API Error", "Could not fetch rates. Check your API key or network.")
            return

        rate = data["conversion_rates"].get(to_code)
        if rate is None:
            messagebox.showerror("Error", f"Conversion rate for {to_code} not found.")
            return

        converted_amount = round(amount * rate, 2)
        result_label.config(text=f"{amount} {from_code} = {converted_amount} {to_code}")

    except Exception as e:
        messagebox.showerror("Error", f"Something went wrong:\n{e}")


# -------------------- Tkinter UI Setup --------------------
win = Tk()
win.title("Currency Converter")
win.config(bg="#7B9A6D")
win.geometry("500x550")

# -------------------- Title --------------------
name_Label = Label(win, text="Currency Converter", font=("Times Roman", 28, "bold"), bg="#7B9A6D", fg="white")
name_Label.place(relx=0.5, y=40, anchor='center')

# -------------------- Amount Entry --------------------
Label(win, text="Enter Amount:", font=("Times New Roman", 16, "bold"), bg="#7B9A6D").place(x=30, y=90)
amount_entry = Entry(win, font=("Times New Roman", 15), justify='center',
                     validate="key", validatecommand=(win.register(lambda P: P.replace('.', '', 1).isdigit() or P == ""), "%P"))
amount_entry.place(x=200, y=90, height=35, width=250)

# -------------------- Currency Dropdowns --------------------
list_Currency = [
    "Indian Rupee", "US Dollar", "Euro", "Pound Sterling",
    "Japanese Yen", "Chinese Yuan Renminbi", "Canadian Dollar",
    "Australian Dollar", "Swiss Franc", "Singapore Dollar"
]

# From Currency
Label(win, text="From:", font=("Times New Roman", 18, "bold"), bg="#7B9A6D").place(x=30, y=150)
currency = StringVar()
com1 = ttk.Combobox(win, values=list_Currency, font=("Times New Roman", 14), textvariable=currency)
com1.place(x=150, y=150, height=35, width=300)
com1.current(0)

# To Currency
Label(win, text="To:", font=("Times New Roman", 18, "bold"), bg="#7B9A6D").place(x=30, y=210)
currency2 = StringVar()
com2 = ttk.Combobox(win, values=list_Currency, font=("Times New Roman", 14), textvariable=currency2)
com2.place(x=150, y=210, height=35, width=300)
com2.current(1)

# -------------------- Convert Button --------------------
convert_btn = Button(win, text="Convert", font=("Times Roman", 20, "bold"),
                     bg="#F2E8CF", command=dataget)
convert_btn.place(x=150, y=280, height=50, width=200)

# -------------------- Result Label --------------------
result_label = Label(win, text="", font=("Times New Roman", 18, "bold"),
                     bg="#7B9A6D", fg="white")
result_label.place(relx=0.5, y=370, anchor="center")

win.mainloop()
