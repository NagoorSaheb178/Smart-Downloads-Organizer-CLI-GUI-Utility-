import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import threading
import pathlib
import os
from core import organize_folder

class OrganizerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Downloads Organizer")
        self.root.geometry("600x500")
        
        # Styles
        self.bg_color = "#f0f0f0"
        self.root.configure(bg=self.bg_color)
        
        # Setup UI
        self.create_widgets()
        
    def create_widgets(self):
        # Header
        header_label = tk.Label(self.root, text="Smart Downloads Organizer", font=("Helvetica", 16, "bold"), bg=self.bg_color)
        header_label.pack(pady=10)
        
        # Path Selection Frame
        path_frame = tk.Frame(self.root, bg=self.bg_color)
        path_frame.pack(pady=5, padx=20, fill="x")
        
        tk.Label(path_frame, text="Target Folder:", bg=self.bg_color).pack(side="left")
        
        self.path_var = tk.StringVar()
        # Default to Downloads
        default_downloads = pathlib.Path.home() / "Downloads"
        self.path_var.set(str(default_downloads))
        
        self.path_entry = tk.Entry(path_frame, textvariable=self.path_var, width=40)
        self.path_entry.pack(side="left", padx=10, fill="x", expand=True)
        
        browse_btn = tk.Button(path_frame, text="Browse", command=self.browse_folder)
        browse_btn.pack(side="left")
        
        # Options Frame
        options_frame = tk.Frame(self.root, bg=self.bg_color)
        options_frame.pack(pady=10)
        
        self.dry_run_var = tk.BooleanVar(value=False)
        self.dry_run_check = tk.Checkbutton(
            options_frame, 
            text="Dry Run (Simulation only)", 
            variable=self.dry_run_var,
            bg=self.bg_color,
            font=("Helvetica", 10)
        )
        self.dry_run_check.pack()
        
        # Action Button
        self.organize_btn = tk.Button(
            self.root, 
            text="Organize Now", 
            command=self.start_organizing,
            bg="#4CAF50", 
            fg="white",
            font=("Helvetica", 12, "bold"),
            padx=20,
            pady=5
        )
        self.organize_btn.pack(pady=10)
        
        # Log Area
        tk.Label(self.root, text="Output Log:", bg=self.bg_color, anchor="w").pack(padx=20, fill="x")
        self.log_area = scrolledtext.ScrolledText(self.root, height=15, state='disabled')
        self.log_area.pack(padx=20, pady=(0, 20), fill="both", expand=True)
        
    def browse_folder(self):
        folder_selected = filedialog.askdirectory()
        if folder_selected:
            self.path_var.set(folder_selected)
            
    def append_log(self, message):
        self.log_area.config(state='normal')
        self.log_area.insert(tk.END, message + "\n")
        self.log_area.see(tk.END)
        self.log_area.config(state='disabled')
        
    def start_organizing(self):
        path = self.path_var.get()
        dry_run = self.dry_run_var.get()
        
        if not path or not os.path.exists(path):
            messagebox.showerror("Error", "Please select a valid folder.")
            return
            
        self.organize_btn.config(state='disabled')
        self.append_log(f"\n--- Starting Organization ---\nPath: {path}\nDry Run: {dry_run}\n")
        
        # Run in separate thread
        thread = threading.Thread(target=self.run_logic, args=(path, dry_run))
        thread.start()
        
    def run_logic(self, path, dry_run):
        try:
            # We use a thread-safe callback
            def thread_safe_log(msg):
                self.root.after(0, self.append_log, msg)
                
            organize_folder(path, dry_run=dry_run, log_callback=thread_safe_log)
            self.root.after(0, lambda: messagebox.showinfo("Success", "Organization Completed!"))
            
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", str(e)))
        finally:
            self.root.after(0, lambda: self.organize_btn.config(state='normal'))

def run_gui():
    root = tk.Tk()
    app = OrganizerGUI(root)
    root.mainloop()

if __name__ == "__main__":
    run_gui()
