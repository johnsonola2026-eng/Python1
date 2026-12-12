import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk


class RestaurantOrderManagement:
    def __init__(self, window):
        self.window = window
        self.window.title("Restaurant Management App")

        self.menu_items = {
            "FRIES MEAL": 2,
            "LUNCH MEAL": 2,
            "BURGER MEAL": 3,
            "PIZZA MEAL": 4,
            "CHEESE BURGER": 2.5,
            "DRINKS": 1,
        }
        self.exchange_rate = 82
        self.setup_background(window)

        frame = ttk.Frame(window)
        frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        ttk.Label(
            frame,
            text="Restaurant Order Management",
            font=("Arial", 20, "bold"),
        ).grid(row=0, column=0, columnspan=3, padx=10, pady=10)

        self.menu_labels = {}
        self.menu_quantities = {}
        self.currency_var = tk.StringVar(value="USD")

        for row, (item, price) in enumerate(self.menu_items.items(), start=1):
            label = ttk.Label(
                frame,
                text=f"{item} (${price:.2f})",
                font=("Arial", 12),
            )
            label.grid(row=row, column=0, padx=10, pady=5)
            self.menu_labels[item] = label

            quantity_entry = ttk.Entry(frame, width=5)
            quantity_entry.insert(0, "0")
            quantity_entry.grid(row=row, column=1, padx=10, pady=5)
            self.menu_quantities[item] = quantity_entry

        currency_row = len(self.menu_items) + 1
        ttk.Label(frame, text="Currency:", font=("Arial", 12)).grid(
            row=currency_row,
            column=0,
            padx=10,
            pady=5,
        )

        currency_dropdown = ttk.Combobox(
            frame,
            textvariable=self.currency_var,
            state="readonly",
            width=18,
            values=("USD", "INR"),
        )
        currency_dropdown.grid(
            row=currency_row,
            column=1,
            padx=10,
            pady=5,
        )
        currency_dropdown.current(0)
        self.currency_var.trace_add("write", self.update_menu_prices)

        order_button = ttk.Button(
            frame,
            text="Place Order",
            command=self.place_order,
        )
        order_button.grid(
            row=currency_row + 1,
            column=0,
            columnspan=3,
            padx=10,
            pady=10,
        )

    def setup_background(self, root):
        bg_width, bg_height = 800, 600
        canvas = tk.Canvas(root, width=bg_width, height=bg_height)
        canvas.pack()

        image_path = Path(__file__).resolve().with_name("Food.png")
        try:
            original_image = tk.PhotoImage(file=str(image_path))
        except tk.TclError as exc:
            messagebox.showerror(
                "Image Error",
                f"Could not load background image:\n{image_path}\n\n{exc}",
                parent=root,
            )
            return

        scale_x = max(1, original_image.width() // bg_width)
        scale_y = max(1, original_image.height() // bg_height)
        scale = max(scale_x, scale_y)
        self.background_image = original_image.subsample(scale, scale)
        canvas.create_image(0, 0, anchor=tk.NW, image=self.background_image)

    def update_menu_prices(self, *_args):
        currency = self.currency_var.get()
        for item, usd_price in self.menu_items.items():
            if currency == "INR":
                price = usd_price * self.exchange_rate
                symbol = "₹"
                text = f"{item} ({symbol}{price:.2f})"
            else:
                text = f"{item} (${usd_price:.2f})"
            self.menu_labels[item].config(text=text)

    def place_order(self):
        currency = self.currency_var.get()
        total = 0.0
        order_lines = []

        for item, usd_price in self.menu_items.items():
            quantity_text = self.menu_quantities[item].get().strip()
            try:
                quantity = int(quantity_text)
                if quantity < 0:
                    raise ValueError
            except ValueError:
                messagebox.showerror(
                    "Invalid Quantity",
                    f"Enter a whole number of 0 or greater for {item}.",
                    parent=self.window,
                )
                return

            if quantity:
                price = usd_price if currency == "USD" else usd_price * self.exchange_rate
                item_total = quantity * price
                total += item_total
                symbol = "$" if currency == "USD" else "₹"
                order_lines.append(
                    f"{quantity} x {item} = {symbol}{item_total:.2f}"
                )

        if not order_lines:
            messagebox.showinfo(
                "Empty Order",
                "Please enter a quantity for at least one item.",
                parent=self.window,
            )
            return

        symbol = "$" if currency == "USD" else "₹"
        summary = "\n".join(order_lines)
        summary += f"\n\nTotal: {symbol}{total:.2f}"
        messagebox.showinfo("Order Summary", summary, parent=self.window)


if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("800x600")
    app = RestaurantOrderManagement(root)
    root.mainloop()
