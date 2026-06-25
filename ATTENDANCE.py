from tkinter import *
from tkinter import ttk, messagebox

# Dictionary to store student records
students = {}

# ---------------- FUNCTIONS ---------------- #

def add_student():
    name = name_entry.get().strip()
    roll = roll_entry.get().strip()

    if name == "" or roll == "":
        messagebox.showwarning("Warning", "Enter Name and Roll Number")
        return

    if roll in students:
        messagebox.showerror("Error", "Roll Number Already Exists")
        return

    students[roll] = {
        "name": name,
        "present": 0,
        "absent": 0
    }

    messagebox.showinfo("Success", "Student Added Successfully")

    name_entry.delete(0, END)
    roll_entry.delete(0, END)


def mark_present():
    roll = attendance_roll_entry.get().strip()

    if roll in students:
        students[roll]["present"] += 1
        messagebox.showinfo("Success", "Marked Present")
    else:
        messagebox.showerror("Error", "Student Not Found")

    attendance_roll_entry.delete(0, END)


def mark_absent():
    roll = attendance_roll_entry.get().strip()

    if roll in students:
        students[roll]["absent"] += 1
        messagebox.showinfo("Success", "Marked Absent")
    else:
        messagebox.showerror("Error", "Student Not Found")

    attendance_roll_entry.delete(0, END)


def show_report():

    for item in tree.get_children():
        tree.delete(item)

    for roll, data in students.items():

        present = data["present"]
        absent = data["absent"]

        total_days = present + absent

        if total_days == 0:
            percentage = 0
        else:
            percentage = (present / total_days) * 100

        tree.insert(
            "",
            END,
            values=(
                data["name"],
                roll,
                present,
                absent,
                f"{percentage:.2f}%"
            )
        )


def save_report():

    file = open("Attendance_Report.txt", "w")

    file.write("ATTENDANCE MANAGEMENT SYSTEM REPORT\n")
    file.write("=" * 70 + "\n")

    file.write(
        f"{'Name':<20}{'Roll No':<20}{'Present':<10}{'Absent':<10}{'Attendance'}\n"
    )

    file.write("=" * 70 + "\n")

    for roll, data in students.items():

        present = data["present"]
        absent = data["absent"]

        total_days = present + absent

        if total_days == 0:
            percentage = 0
        else:
            percentage = (present / total_days) * 100

        file.write(
            f"{data['name']:<20}{roll:<20}{present:<10}{absent:<10}{percentage:.2f}%\n"
        )

    file.close()

    messagebox.showinfo(
        "Saved",
        "Attendance Report Saved Successfully"
    )


# ---------------- GUI WINDOW ---------------- #

root = Tk()
root.title("Attendance Management System")
root.geometry("1000x650")
root.configure(bg="lightblue")

# ---------------- TITLE CANVAS ---------------- #

canvas = Canvas(root, width=950, height=80, bg="navy")
canvas.pack(pady=10)

canvas.create_text(
    475,
    40,
    text="ATTENDANCE MANAGEMENT SYSTEM",
    fill="white",
    font=("Arial", 24, "bold")
)

# ---------------- ADD STUDENT ---------------- #

Label(
    root,
    text="Student Name",
    font=("Arial", 12, "bold"),
    bg="lightblue"
).pack()

name_entry = Entry(root, width=30, font=("Arial", 12))
name_entry.pack()

Label(
    root,
    text="Roll Number",
    font=("Arial", 12, "bold"),
    bg="lightblue"
).pack()

roll_entry = Entry(root, width=30, font=("Arial", 12))
roll_entry.pack()

Button(
    root,
    text="Add Student",
    command=add_student,
    bg="green",
    fg="white",
    font=("Arial", 12, "bold")
).pack(pady=10)

# ---------------- ATTENDANCE ---------------- #

Label(
    root,
    text="Enter Roll Number",
    font=("Arial", 12, "bold"),
    bg="lightblue"
).pack()

attendance_roll_entry = Entry(root, width=30, font=("Arial", 12))
attendance_roll_entry.pack()

Button(
    root,
    text="Mark Present",
    command=mark_present,
    bg="blue",
    fg="white",
    width=15
).pack(pady=5)

Button(
    root,
    text="Mark Absent",
    command=mark_absent,
    bg="red",
    fg="white",
    width=15
).pack(pady=5)

# ---------------- REPORT BUTTONS ---------------- #

Button(
    root,
    text="Show Report",
    command=show_report,
    bg="orange",
    font=("Arial", 12, "bold")
).pack(pady=10)

Button(
    root,
    text="Save Report",
    command=save_report,
    bg="purple",
    fg="white",
    font=("Arial", 12, "bold")
).pack(pady=5)

# ---------------- TABLE ---------------- #

columns = (
    "Name",
    "Roll Number",
    "Present Days",
    "Absent Days",
    "Attendance %"
)

tree = ttk.Treeview(
    root,
    columns=columns,
    show="headings",
    height=12
)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=180, anchor=CENTER)

tree.pack(pady=20)

# ---------------- RUN PROGRAM ---------------- #

root.mainloop()

