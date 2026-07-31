import os
import hashlib
import tkinter as tk
from tkinter import filedialog, messagebox
from datetime import datetime



def get_hash(file_path):
    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                sha256.update(chunk)

        return sha256.hexdigest()

    except Exception as e:
        return f"Error: {e}"


def analyze_file():
    file_path = path_var.get()

    if not file_path:
        messagebox.showwarning(
            "No File",
            "Please select a file first."
        )
        return

    if not os.path.exists(file_path):
        messagebox.showerror(
            "Error",
            "File does not exist."
        )
        return


    file_size = os.path.getsize(file_path)

    created = datetime.fromtimestamp(
        os.path.getctime(file_path)
    )

    modified = datetime.fromtimestamp(
        os.path.getmtime(file_path)
    )


    hidden = bool(
        os.stat(file_path).st_file_attributes & 2
    )


    readonly = not os.access(
        file_path,
        os.W_OK
    )


    file_info = f"""
FILE INFORMATION

Name:
{os.path.basename(file_path)}

Path:
{file_path}


SIZE:
{file_size:,} bytes


SHA-256:
{get_hash(file_path)}


Created:
{created}


Modified:
{modified}


Extension:
{os.path.splitext(file_path)[1]}


Hidden:
{hidden}


Read Only:
{readonly}
"""


    results.delete("1.0", tk.END)
    results.insert(
        tk.END,
        file_info
    )



def browse_file():

    file_path = filedialog.askopenfilename(
        title="Select File"
    )

    if file_path:
        path_var.set(file_path)
        status.config(
            text="File selected"
        )



def delete_file():

    file_path = path_var.get()


    if not file_path:
        messagebox.showwarning(
            "No File",
            "Select a file first."
        )
        return


    confirm = messagebox.askyesno(
        "Confirm",
        f"Delete this file?\n\n{file_path}"
    )


    if confirm:

        try:
            os.remove(file_path)

            messagebox.showinfo(
                "Deleted",
                "File deleted."
            )

            path_var.set("")

            results.delete(
                "1.0",
                tk.END
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )




root = tk.Tk()

root.title(
    "File Inspector Security Tool"
)

root.geometry(
    "850x600"
)

root.resizable(
    False,
    False
)



title = tk.Label(
    root,
    text="FILE INSPECTOR",
    font=("Arial", 22, "bold")
)

title.pack(
    pady=15
)



path_var = tk.StringVar()



entry = tk.Entry(
    root,
    textvariable=path_var,
    width=95
)

entry.pack(
    padx=10,
    pady=5
)



status = tk.Label(
    root,
    text="Waiting for file...",
    font=("Arial", 12)
)

status.pack()



button_frame = tk.Frame(root)

button_frame.pack(
    pady=15
)



tk.Button(
    button_frame,
    text="Browse",
    width=15,
    command=browse_file
).grid(
    row=0,
    column=0,
    padx=5
)



tk.Button(
    button_frame,
    text="Scan File",
    width=15,
    command=analyze_file
).grid(
    row=0,
    column=1,
    padx=5
)



tk.Button(
    button_frame,
    text="Delete",
    width=15,
    command=delete_file
).grid(
    row=0,
    column=2,
    padx=5
)



results = tk.Text(
    root,
    height=22,
    width=100
)

results.pack(
    padx=10,
    pady=10
)



root.mainloop()