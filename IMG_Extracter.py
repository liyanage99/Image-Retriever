import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox

def select_txt_file():
    txt_path.set(filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")]))


def select_main_folder():
    folder_path.set(filedialog.askdirectory())


def retrieve_files():
    txt_file = txt_path.get()
    main_dir = folder_path.get()

    if not txt_file or not main_dir:
        messagebox.showerror("Error", "Please select both the text file and the folder.")
        return

    # Read filenames from txt file
    try:
        with open(txt_file, 'r', encoding='utf-8') as f:
            target_filenames = [line.strip() for line in f if line.strip()]
    except Exception as e:
        messagebox.showerror("Error", f"Failed to read txt file: {e}")
        return

    # Prepare output folder
    output_folder = os.path.join(main_dir, "actual images")
    os.makedirs(output_folder, exist_ok=True)

    # Walk through directory to find matching files
    found_files = 0
    for root, _, files in os.walk(main_dir):
        for file in files:
            if file in target_filenames:
                src = os.path.join(root, file)
                dst = os.path.join(output_folder, file)
                try:
                    shutil.copy2(src, dst)
                    found_files += 1
                except Exception as e:
                    print(f"Failed to copy {file}: {e}")

    messagebox.showinfo("Done", f"{found_files} file(s) copied to 'actual images'.")


# GUI Setup
root = tk.Tk()
root.title("Retrieve Files from Names")
root.geometry("500x250")
root.resizable(False, False)

txt_path = tk.StringVar()
folder_path = tk.StringVar()

tk.Label(root, text="Step 1: Select .txt file with filenames").pack(pady=5)
tk.Entry(root, textvariable=txt_path, width=60).pack(pady=2)
tk.Button(root, text="Browse TXT File", command=select_txt_file).pack(pady=2)

tk.Label(root, text="Step 2: Select Main Folder").pack(pady=10)
tk.Entry(root, textvariable=folder_path, width=60).pack(pady=2)
tk.Button(root, text="Browse Folder", command=select_main_folder).pack(pady=2)

tk.Button(root, text="Start Retrieving Files", command=retrieve_files, bg="blue", fg="white", height=2).pack(pady=20)

root.mainloop()
