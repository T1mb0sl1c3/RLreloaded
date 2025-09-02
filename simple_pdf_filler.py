#!/usr/bin/env python3
"""
Simplified PDF Filler for debugging
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv
import os
import subprocess
import platform
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

class SimplePDFFiller:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple PDF Filler - Debug Version")
        self.root.geometry("600x500")
        
        # Data storage
        self.people_data = []
        
        # Load people data
        self.load_people_data()
        
        # Create GUI
        self.create_widgets()
        
    def load_people_data(self):
        """Load people data from CSV file"""
        try:
            with open('people_data.csv', 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                self.people_data = list(reader)
                print(f"Loaded {len(self.people_data)} people from CSV")
        except Exception as e:
            print(f"Error loading CSV: {e}")
            messagebox.showerror("Error", f"Error loading CSV file: {str(e)}")
            self.people_data = []
    
    def create_widgets(self):
        """Create the GUI widgets"""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text="Simple PDF Filler - Debug Version", 
                               font=('Arial', 14, 'bold'))
        title_label.pack(pady=(0, 20))
        
        # Status label
        self.status_label = ttk.Label(main_frame, text=f"Loaded {len(self.people_data)} people from CSV")
        self.status_label.pack(pady=(0, 10))
        
        # Auto-open option
        self.auto_open_var = tk.BooleanVar(value=True)
        auto_open_check = ttk.Checkbutton(main_frame, text="Automatically open PDF after generation", 
                                        variable=self.auto_open_var)
        auto_open_check.pack(pady=(0, 10))
        
        # People list
        ttk.Label(main_frame, text="Select a person:").pack(anchor=tk.W, pady=(10, 5))
        
        # Create listbox for people
        self.people_listbox = tk.Listbox(main_frame, height=10)
        self.people_listbox.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Populate listbox
        self.populate_listbox()
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=10)
        
        ttk.Button(button_frame, text="Generate PDF", command=self.generate_pdf).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Test PDF Creation", command=self.test_pdf).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Exit", command=self.root.quit).pack(side=tk.LEFT, padx=5)
        
        # Bind selection event
        self.people_listbox.bind('<<ListboxSelect>>', self.on_select)
    
    def populate_listbox(self):
        """Populate the listbox with people data"""
        self.people_listbox.delete(0, tk.END)
        for person in self.people_data:
            display_text = f"{person.get('Name', '')} {person.get('Vorname', '')} - {person.get('Ort', '')}"
            self.people_listbox.insert(tk.END, display_text)
    
    def on_select(self, event):
        """Handle listbox selection"""
        selection = self.people_listbox.curselection()
        if selection:
            index = selection[0]
            person = self.people_data[index]
            print(f"Selected: {person.get('Name', '')} {person.get('Vorname', '')}")
    
    def get_selected_person(self):
        """Get the currently selected person"""
        selection = self.people_listbox.curselection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a person from the list!")
            return None
        
        index = selection[0]
        return self.people_data[index]
    
    def open_pdf(self, filepath):
        """Open PDF file with default system application"""
        try:
            system = platform.system()
            if system == "Windows":
                os.startfile(filepath)
            elif system == "Darwin":  # macOS
                subprocess.run(["open", filepath])
            else:  # Linux and others
                subprocess.run(["xdg-open", filepath])
            print(f"Opened PDF: {filepath}")
        except Exception as e:
            print(f"Could not open PDF: {e}")
            messagebox.showwarning("Warning", f"PDF created but could not open automatically: {e}")

    def test_pdf(self):
        """Test PDF creation without person data"""
        try:
            filename = "debug_test.pdf"
            c = canvas.Canvas(filename, pagesize=A4)
            width, height = A4
            
            c.setFont("Helvetica-Bold", 16)
            c.drawString(50, height - 50, "Debug Test PDF")
            
            c.setFont("Helvetica", 12)
            c.drawString(50, height - 100, "This is a test to verify PDF generation works.")
            
            c.save()
            messagebox.showinfo("Success", f"Test PDF created: {filename}")
            print(f"Test PDF created: {filename}")
            
            # Ask if user wants to open the PDF
            if messagebox.askyesno("Open PDF", "Would you like to open the test PDF?"):
                self.open_pdf(filename)
                
        except Exception as e:
            messagebox.showerror("Error", f"Test PDF creation failed: {str(e)}")
            print(f"Test PDF creation failed: {e}")
    
    def generate_pdf(self):
        """Generate filled PDF for selected person"""
        person = self.get_selected_person()
        if not person:
            return
        
        try:
            # Create output filename
            output_filename = f"{person['Name']}_{person['Vorname']}_filled.pdf"
            
            # Ask for save location
            output_path = filedialog.asksaveasfilename(
                title="Save filled PDF as",
                defaultextension=".pdf",
                initialfile=output_filename,
                filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
            )
            
            if not output_path:
                print("User cancelled save dialog")
                return
            
            print(f"Generating PDF for {person['Name']} {person['Vorname']}")
            print(f"Saving to: {output_path}")
            
            # Create the PDF
            c = canvas.Canvas(output_path, pagesize=A4)
            width, height = A4
            
            # Title
            c.setFont("Helvetica-Bold", 16)
            c.drawString(50, height - 50, "Personendaten - Betreuungsverfahren")
            
            # Data fields
            c.setFont("Helvetica", 12)
            y_position = height - 100
            
            fields = [
                ("Name:", person.get('Name', '')),
                ("Vorname:", person.get('Vorname', '')),
                ("PLZ:", person.get('PLZ', '')),
                ("Straße:", person.get('Straße', '')),
                ("Ort:", person.get('Ort', '')),
                ("Amtsgericht:", person.get('Amtsgericht', '')),
                ("AG PLZ:", person.get('AG PLZ', '')),
                ("AG Ort:", person.get('AG Ort', '')),
                ("Geschäftsnummer:", person.get('Geschäftsnummer', '')),
                ("Betreungsverfahren:", person.get('Betreungsverfahren', ''))
            ]
            
            for label, value in fields:
                c.drawString(50, y_position, f"{label} {value}")
                y_position -= 25
            
            c.save()
            
            messagebox.showinfo("Success", f"PDF generated successfully!\nSaved as: {output_path}")
            print(f"PDF generated successfully: {output_path}")
            
            # Automatically open the PDF based on user preference
            if self.auto_open_var.get():
                self.open_pdf(output_path)
            else:
                if messagebox.askyesno("Open PDF", "PDF created successfully! Would you like to open it now?"):
                    self.open_pdf(output_path)
            
        except Exception as e:
            messagebox.showerror("Error", f"Error generating PDF: {str(e)}")
            print(f"Error generating PDF: {e}")

def main():
    root = tk.Tk()
    app = SimplePDFFiller(root)
    root.mainloop()

if __name__ == "__main__":
    main()
