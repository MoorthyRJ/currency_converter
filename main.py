import datetime
import requests
import customtkinter as ctk
import json
import os

ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")

def fetch_rates():
    url = "https://api.exchangerate-api.com/v4/latest/usd"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data.get("rates"),f"successfully fetched current rates {datetime.datetime.now():%d:%m:%Y}."
    except Exception:
        with open("rates.json", "r") as f:
            data = json.load(f)
        return data,f"Rates as of {datetime.datetime.fromtimestamp(os.path.getmtime('rates.json')):%d:%m:%Y}."

def load_rates():
    
        with open("rates.json", "w") as f:
            json.dump(fetch_rates(),f)
        
            
   
load_rates()
class CurrencyConverterApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Currency Converter")

        self.geometry("450x400")
        
        self.header_label=ctk.CTkLabel(self,text="Currency Converter",font=("Arial",22,"bold"))
        self.header_label.pack(pady=(25,15))
        self.resizable(False, False)

        self.card_frame = ctk.CTkFrame(self, corner_radius=15)
        self.card_frame.pack(pady= 10, padx=20, fill="both", expand=True)
        self.card_frame.columnconfigure((0,1,2),weight=1)

        self.rates, message = fetch_rates()
        self.status_message = ctk.StringVar(value=message)
        self.result_text = ctk.StringVar(value="Enter values and press Convert")
        self.currencies = sorted(self.rates.keys())
        self.create_widgets()
        
        

    def create_widgets(self):
        ctk.CTkLabel(
            self.card_frame,
            text="From Currency  ",
            font=("Arial", 12, "bold")
        ).grid(row=0, column=0, pady=(15,2))
        ctk.CTkLabel(
            self.card_frame,
            text="Amount",
            font=("Arial", 12, "bold")
        ).grid(row=0, column=1, pady=(15,2))
        ctk.CTkLabel(
            self.card_frame,
            text="To Currency  ",
            font=("Arial", 12, "bold")
        ).grid(row=0, column=2, pady=(15,2))

    
        self.currency_to = ctk.CTkComboBox(self.card_frame, width=100, values=self.currencies)
        self.currency_to.set("INR")
        self.currency_to.grid(row=1, column=0, padx=10, pady=5)

        self.amount_entry = ctk.CTkEntry(self.card_frame, width=12, placeholder_text="100", justify="center")
        self.amount_entry.insert(0, "100")
        self.amount_entry.grid(row=1, column=1, columnspan=1, padx=15, pady=(0,20), sticky="ew")

        self.currency_from = ctk.CTkComboBox(self.card_frame, width=100, values=self.currencies)
        self.currency_from.set("INR")
        self.currency_from.grid(row=1, column=2, padx=10, pady=5)

        

        swap_button = ctk.CTkButton(
            self.card_frame,
            text="Swap currencies ↔",fg_color="gray",hover_color="#3a3a3a",border_width=1,
            command=self.swap_currencies )
        swap_button.grid(row=2, column=0, columnspan=3, pady=15)

        self.result_label = ctk.CTkLabel(
            self.card_frame,
            textvariable=self.result_text,
            font=("Arial", 20, "bold"),
            text_color="#1f538d",
            wraplength=320,
            justify="center",
        )
        self.result_label.grid(row=3, column=0, columnspan=3, pady=10)

        button_frame = ctk.CTkFrame(self)
        button_frame.pack(pady=10, padx=20, fill="x")

        convert_button = ctk.CTkButton(button_frame, text="Convert",width=180, command=self.convert)
        convert_button.pack(side="left", expand=True, padx=10)
        

        reset_button = ctk.CTkButton(button_frame, text="Reset", width=180, command=self.reset)
        reset_button.pack(side="right", expand=True, padx=10)

        button_frame.columnconfigure(0, weight=1)
        button_frame.columnconfigure(1, weight=1)

        self.status_label = ctk.CTkLabel(
            self,
            textvariable=self.status_message,
            font=("Arial", 10),text_color="gray"
            
        )
        self.status_label.pack(side="bottom", pady=5)

    def convert(self):
        from_code = self.currency_to.get().strip().upper()
        to_code = self.currency_from.get().strip().upper()
        raw_amount = self.amount_entry.get().strip()

        if not raw_amount:
            self.result_text.set("Please enter an amount.")
            return

        try:
            amount = float(raw_amount)
        except ValueError:
            self.result_text.set("Enter a numeric amount.")
            return

        if amount < 0:
            self.result_text.set("Amount must be zero or positive.")
            return

        if from_code not in self.rates or to_code not in self.rates:
            self.result_text.set("Use a supported currency code like USD, INR, EUR.")
            return

        converted = amount / self.rates[from_code] * self.rates[to_code]
        self.result_text.set(f"{amount:.2f} {from_code} = {converted:.2f} {to_code}")
        

    def swap_currencies(self):
        to_code = self.currency_to.get()
        from_code = self.currency_from.get()
        self.currency_to.set(from_code)
        self.currency_from.set(to_code)
        self.convert()

    def reset(self):
        self.currency_to.set("")
        self.amount_entry.delete(0, "end")
        self.currency_from.set("")
        self.result_text.set("Enter values and press Convert")
        


if __name__ == "__main__":
    app = CurrencyConverterApp()
    app.mainloop()
