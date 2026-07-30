import os
import tkinter as tk
from tkinter import filedialog, messagebox

def browse_file():
    file_path = filedialog.askopenfilename(
        title="Select a file to delete"
    )
    if file_path:
        path_var.set(file_path)

def delete_file():
    file_path = path_var.get()

    if not file_path:
        messagebox.showwarning("No File", "Please select a file first.")
        return

    if not os.path.exists(file_path):
        messagebox.showerror("Error", "The file does not exist.")
        return

    confirm = messagebox.askyesno(
        "Confirm Delete",
        f"Are you sure you want to permanently delete:\n\n{file_path}"
    )

    if not confirm:
        return

    try:
        os.remove(file_path)
        messagebox.showinfo("Success", "File deleted successfully.")
        path_var.set("")
    except PermissionError:
        messagebox.showerror(
            "Permission Denied",
            "Run the script as Administrator or close any program using the file."
        )
    except Exception as e:
        messagebox.showerror("Error", str(e))

root = tk.Tk()
root.title("File Deleter")
root.geometry("600x180")
root.resizable(False, False)

path_var = tk.StringVar()

tk.Label(root, text="Selected File:").pack(pady=(10,0))

entry = tk.Entry(root, textvariable=path_var, width=80)
entry.pack(padx=10, pady=5)

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Button(frame, text="Browse", width=15, command=browse_file).grid(row=0, column=0, padx=5)
tk.Button(frame, text="Delete", width=15, command=delete_file).grid(row=0, column=1, padx=5)

root.mainloop()