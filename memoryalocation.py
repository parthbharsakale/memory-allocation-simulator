import tkinter as tk
from tkinter import ttk, messagebox

memory_blocks = []
processes = []


# Add Multiple Memory Blocks
def add_memory():
    try:
        values = memory_entry.get().split(",")

        sizes = [int(x.strip()) for x in values]

        if not sizes or any(x <= 0 for x in sizes):
            raise ValueError

        for size in sizes:
            memory_blocks.append(size)

            memory_list.insert(
                "", "end",
                values=(f"B{len(memory_blocks)}", size)
            )

        memory_entry.delete(0, tk.END)

    except ValueError:
        messagebox.showerror(
            "Error",
            "Enter valid positive numbers separated by commas!"
        )


# Add Multiple Processes
def add_process():
    try:
        values = process_entry.get().split(",")

        sizes = [int(x.strip()) for x in values]

        if not sizes or any(x <= 0 for x in sizes):
            raise ValueError

        for size in sizes:
            processes.append(size)

            process_list.insert(
                "", "end",
                values=(f"P{len(processes)}", size)
            )

        process_entry.delete(0, tk.END)

    except ValueError:
        messagebox.showerror(
            "Error",
            "Enter valid positive numbers separated by commas!"
        )


# Clear All Data
def clear_all():

    memory_blocks.clear()
    processes.clear()

    for item in memory_list.get_children():
        memory_list.delete(item)

    for item in process_list.get_children():
        process_list.delete(item)

    for item in result_list.get_children():
        result_list.delete(item)


# Run Memory Allocation
def run_simulation():

    if not memory_blocks or not processes:
        messagebox.showwarning(
            "Warning",
            "Please add Memory Blocks and Processes first!"
        )
        return

    algorithm = algorithm_box.get()

    remaining = memory_blocks.copy()
    allocated = [False] * len(memory_blocks)

    for item in result_list.get_children():
        result_list.delete(item)

    for p_index, process_size in enumerate(processes):

        selected = -1

        # First Fit
        if algorithm == "First Fit":

            for i in range(len(remaining)):

                if not allocated[i] and remaining[i] >= process_size:
                    selected = i
                    break

        # Best Fit
        elif algorithm == "Best Fit":

            best_size = float("inf")

            for i in range(len(remaining)):

                if not allocated[i] and remaining[i] >= process_size:

                    if remaining[i] < best_size:
                        best_size = remaining[i]
                        selected = i

        # Worst Fit
        elif algorithm == "Worst Fit":

            worst_size = -1

            for i in range(len(remaining)):

                if not allocated[i] and remaining[i] >= process_size:

                    if remaining[i] > worst_size:
                        worst_size = remaining[i]
                        selected = i

        # Display Result
        if selected != -1:

            block_name = f"B{selected + 1}"

            remaining[selected] -= process_size
            allocated[selected] = True

            status = "Allocated"

        else:

            block_name = "-"
            status = "Not Allocated"

        result_list.insert(
            "",
            "end",
            values=(
                f"P{p_index + 1}",
                process_size,
                block_name,
                status
            )
        )


# Main Window
root = tk.Tk()

root.title("Memory Allocation Simulator")
root.geometry("850x650")
root.configure(bg="#eef2f7")


# Title
title = tk.Label(
    root,
    text="Memory Allocation Simulator",
    font=("Arial", 23, "bold"),
    bg="#eef2f7",
    fg="#17365d"
)

title.pack(pady=20)


# Input Frame
input_frame = tk.Frame(root, bg="#eef2f7")
input_frame.pack(pady=10)


# Memory Block Frame
memory_frame = tk.LabelFrame(
    input_frame,
    text="Memory Blocks",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=15
)

memory_frame.grid(row=0, column=0, padx=15)


tk.Label(
    memory_frame,
    text="Block Size (KB):"
).pack()

memory_entry = tk.Entry(
    memory_frame,
    width=30,
    font=("Arial", 11)
)

memory_entry.pack(pady=8)

tk.Button(
    memory_frame,
    text="Add Memory",
    command=add_memory,
    bg="#2878b5",
    fg="white",
    width=15
).pack(pady=5)

tk.Label(
    memory_frame,
    text="Example: 100,500,200,300",
    font=("Arial", 9)
).pack()

memory_list = ttk.Treeview(
    memory_frame,
    columns=("Block", "Size"),
    show="headings",
    height=6
)

memory_list.heading("Block", text="Block")
memory_list.heading("Size", text="Size (KB)")

memory_list.column("Block", width=100, anchor="center")
memory_list.column("Size", width=100, anchor="center")

memory_list.pack(pady=10)


# Process Frame
process_frame = tk.LabelFrame(
    input_frame,
    text="Processes",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=15
)

process_frame.grid(row=0, column=1, padx=15)


tk.Label(
    process_frame,
    text="Process Size (KB):"
).pack()

process_entry = tk.Entry(
    process_frame,
    width=30,
    font=("Arial", 11)
)

process_entry.pack(pady=8)

tk.Button(
    process_frame,
    text="Add Process",
    command=add_process,
    bg="#2878b5",
    fg="white",
    width=15
).pack(pady=5)

tk.Label(
    process_frame,
    text="Example: 150,90,250",
    font=("Arial", 9)
).pack()

process_list = ttk.Treeview(
    process_frame,
    columns=("Process", "Size"),
    show="headings",
    height=6
)

process_list.heading("Process", text="Process")
process_list.heading("Size", text="Size (KB)")

process_list.column("Process", width=100, anchor="center")
process_list.column("Size", width=100, anchor="center")

process_list.pack(pady=10)


# Algorithm Selection
algorithm_frame = tk.Frame(
    root,
    bg="#eef2f7"
)

algorithm_frame.pack(pady=20)

tk.Label(
    algorithm_frame,
    text="Select Algorithm:",
    font=("Arial", 12, "bold"),
    bg="#eef2f7"
).pack(side="left", padx=10)

algorithm_box = ttk.Combobox(
    algorithm_frame,
    values=[
        "First Fit",
        "Best Fit",
        "Worst Fit"
    ],
    state="readonly",
    width=18
)

algorithm_box.current(0)
algorithm_box.pack(side="left", padx=5)


# Run Button
tk.Button(
    algorithm_frame,
    text="Run Simulation",
    command=run_simulation,
    bg="#16834a",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=10
).pack(side="left", padx=10)


# Clear Button
tk.Button(
    algorithm_frame,
    text="Clear All",
    command=clear_all,
    bg="#c0392b",
    fg="white",
    font=("Arial", 11, "bold")
).pack(side="left", padx=5)


# Results Frame
result_frame = tk.LabelFrame(
    root,
    text="Allocation Results",
    font=("Arial", 13, "bold"),
    padx=15,
    pady=15
)

result_frame.pack(
    fill="both",
    expand=True,
    padx=30,
    pady=15
)


result_list = ttk.Treeview(
    result_frame,
    columns=("Process", "Size", "Block", "Status"),
    show="headings",
    height=10
)

result_list.heading("Process", text="Process")
result_list.heading("Size", text="Size (KB)")
result_list.heading("Block", text="Memory Block")
result_list.heading("Status", text="Status")

result_list.column("Process", width=150, anchor="center")
result_list.column("Size", width=150, anchor="center")
result_list.column("Block", width=180, anchor="center")
result_list.column("Status", width=180, anchor="center")

result_list.pack(fill="both", expand=True)


# Run Application
root.mainloop()