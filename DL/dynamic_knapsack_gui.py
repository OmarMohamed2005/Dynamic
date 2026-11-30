import tkinter as tk
from tkinter import ttk, messagebox

# ==================== LOGIC PART ====================

def calculate_knapsack_dp(item_weights, item_profits, max_capacity):
    items_count = len(item_weights)
    memo_table = [[0] * (max_capacity + 1) for _ in range(items_count + 1)]

    for i in range(1, items_count + 1):
        for w in range(max_capacity + 1):
            memo_table[i][w] = memo_table[i - 1][w]

            if item_weights[i - 1] <= w:
                memo_table[i][w] = max(
                    memo_table[i][w],
                    item_profits[i - 1] + memo_table[i - 1][w - item_weights[i - 1]]
                )

    chosen_indices = []
    current_weight = max_capacity

    for i in range(items_count, 0, -1):
        if memo_table[i][current_weight] != memo_table[i - 1][current_weight]:
            chosen_indices.append(i - 1)
            current_weight -= item_weights[i - 1]

    chosen_indices.reverse()
    return memo_table[items_count][max_capacity], chosen_indices, memo_table


def run_optimization():
    try:
        names = [item.strip() for item in name_input_field.get().split(",")]
        weights = [int(w.strip()) for w in weight_input_field.get().split(",")]
        profits = [int(p.strip()) for p in profit_input_field.get().split(",")]
        capacity = int(capacity_input_field.get().strip())

        if not names or any(not n for n in names):
            raise ValueError("Please enter a valid name for each item.")

        if len(names) != len(weights) or len(weights) != len(profits):
            raise ValueError("The number of names, weights, and profits must match.")

        if any(w <= 0 for w in weights):
            raise ValueError("All weights must be positive integers greater than zero.")

        if any(p < 0 for p in profits):
            raise ValueError("Profits/Values cannot be negative.")

        if capacity < 0 or capacity > 150:
            raise ValueError("Knapsack capacity must be between 0 and 150.")

        if len(names) > 40:
            raise ValueError("Maximum allowed items count is 40.")

        max_val, selected_idx, dp_grid = calculate_knapsack_dp(weights, profits, capacity)

        total_w = sum(weights[i] for i in selected_idx)
        selected_item_names = [names[i] for i in selected_idx]

        result_display_label.config(
            text=(
                f"Status: Computation Successful!\n"
                f"Maximum Profit Value: {max_val}    |    Total Weight Used: {total_w}\n"
                f"Selected Optimal Items: {', '.join(selected_item_names) if selected_item_names else 'None'}"
            )
        )

        for row in matrix_table.get_children():
            matrix_table.delete(row)

        matrix_table["columns"] = ["item_col"] + [str(w) for w in range(capacity + 1)]

        matrix_table.heading("item_col", text="Items / Capacity Matrix")
        matrix_table.column("item_col", width=160, anchor="center")

        for w in range(capacity + 1):
            matrix_table.heading(str(w), text=str(w))
            matrix_table.column(str(w), width=65, anchor="center")

        matrix_table.insert("", "end", values=("Base State (0)", *dp_grid[0]))

        for i in range(1, len(names) + 1):
            matrix_table.insert("", "end", values=(names[i - 1], *dp_grid[i]))

    except ValueError as err:
        messagebox.showerror("Input Validation Error", str(err))


# ==================== GUI PART ====================

root = tk.Tk()
root.title("Dynamic Programming - Smart Knapsack System")
root.geometry("1200x800")
root.state("zoomed") # فتح النافذة على الشاشة كاملة لتملأ الشاشة بعرض وارتفاع واسع
root.configure(bg="#F0F8FF") # لون أبيض سماوي فاتح جداً (AliceBlue)

style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview", 
                background="#FFFFFF", 
                foreground="#003366", 
                fieldbackground="#FFFFFF", 
                rowheight=28,
                font=("Arial", 10))
style.configure("Treeview.Heading", 
                background="#87CEEB", 
                foreground="#002244", 
                font=("Arial", 11, "bold"))

# Header Section
header_frame = tk.Frame(root, bg="#B0E0E6", pady=15)
header_frame.pack(fill="x")

main_title = tk.Label(
    header_frame,
    text="0/1 KNAPSACK OPTIMIZATION & DYNAMIC PROGRAMMING SOLVER",
    font=("Arial", 18, "bold"),
    bg="#B0E0E6",
    foreground="#003366"
)
main_title.pack()

sub_title = tk.Label(
    header_frame,
    text="Advanced Algorithmic Decision Support System for Resource Allocation",
    font=("Arial", 11, "italic"),
    bg="#B0E0E6",
    foreground="#004080"
)
sub_title.pack(pady=4)

# Main Content Layout Container
content_frame = tk.Frame(root, bg="#F0F8FF", padx=20, pady=15)
content_frame.pack(fill="both", expand=True)

# Input Section (Grid structured)
input_container = tk.LabelFrame(
    content_frame, 
    text=" Configuration & Parameters Input Panel ", 
    font=("Arial", 12, "bold"), 
    bg="#F0F8FF", 
    fg="#003366", 
    padx=20, 
    pady=15
)
input_container.pack(fill="x", pady=5)

def create_light_label(parent, text):
    return tk.Label(parent, text=text, font=("Arial", 11, "bold"), bg="#F0F8FF", fg="#003366")

def create_light_entry(parent):
    return tk.Entry(parent, width=70, font=("Arial", 11), bg="#FFFFFF", fg="#000000", bd=2, relief="groove", insertbackground="black")

create_light_label(input_container, text="Item Names (Comma Separated):").grid(row=0, column=0, padx=10, pady=8, sticky="e")
name_input_field = create_light_entry(input_container)
name_input_field.grid(row=0, column=1, padx=10, pady=8, sticky="w")

create_light_label(input_container, text="Item Weights (Comma Separated):").grid(row=1, column=0, padx=10, pady=8, sticky="e")
weight_input_field = create_light_entry(input_container)
weight_input_field.grid(row=1, column=1, padx=10, pady=8, sticky="w")

create_light_label(input_container, text="Item Values / Profits (Comma Separated):").grid(row=2, column=0, padx=10, pady=8, sticky="e")
profit_input_field = create_light_entry(input_container)
profit_input_field.grid(row=2, column=1, padx=10, pady=8, sticky="w")

create_light_label(input_container, text="Maximum Capacity:").grid(row=3, column=0, padx=10, pady=8, sticky="e")
capacity_input_field = tk.Entry(input_container, width=25, font=("Arial", 11), bg="#FFFFFF", fg="#000000", bd=2, relief="groove", insertbackground="black")
capacity_input_field.grid(row=3, column=1, padx=10, pady=8, sticky="w")

# Execution Button
execute_btn = tk.Button(
    content_frame,
    text="RUN OPTIMIZATION ALGORITHM (SOLVE)",
    command=run_optimization,
    font=("Arial", 12, "bold"),
    bg="#00BFFF",
    fg="#FFFFFF",
    activebackground="#1E90FF",
    activeforeground="white",
    padx=25,
    pady=8,
    relief="raised",
    bd=3
)
execute_btn.pack(pady=12)

# Results Display Section
result_display_label = tk.Label(
    content_frame,
    text="System Ready. Please populate the input fields above and click 'Run Optimization Algorithm'.",
    font=("Arial", 11, "bold"),
    bg="#E0FFFF",
    fg="#004080",
    padx=15,
    pady=10,
    relief="solid",
    bd=1,
    justify="left"
)
result_display_label.pack(fill="x", pady=5)

# Table Title & Section
table_title = tk.Label(
    content_frame,
    text="Dynamic Programming Computation Matrix Table",
    font=("Arial", 12, "bold"),
    bg="#F0F8FF",
    fg="#003366"
)
table_title.pack(anchor="w", pady=(10, 5))

table_container = tk.Frame(content_frame, bg="#FFFFFF", bd=2, relief="groove")
table_container.pack(fill="both", expand=True, pady=5)

scrollbar_x = ttk.Scrollbar(table_container, orient="horizontal")
scrollbar_y = ttk.Scrollbar(table_container, orient="vertical")

matrix_table = ttk.Treeview(
    table_container,
    show="headings",
    xscrollcommand=scrollbar_x.set,
    yscrollcommand=scrollbar_y.set
)

scrollbar_x.config(command=matrix_table.xview)
scrollbar_y.config(command=matrix_table.yview)

scrollbar_x.pack(side="bottom", fill="x")
scrollbar_y.pack(side="right", fill="y")
matrix_table.pack(side="left", fill="both", expand=True)

root.mainloop()