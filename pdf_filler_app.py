import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv
import os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import tempfile

class PDFFillerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF Filler - Person Selection")
        self.root.geometry("800x600")
        
        # Data storage
        self.people_data = []
        self.template_pdf_path = None
        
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
        except FileNotFoundError:
            messagebox.showerror("Error", "people_data.csv file not found!")
            self.people_data = []
        except Exception as e:
            messagebox.showerror("Error", f"Error loading CSV file: {str(e)}")
            self.people_data = []
    
    def create_widgets(self):
        """Create the GUI widgets"""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="PDF Filler - Person Selection", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Template PDF selection
        ttk.Label(main_frame, text="Template PDF:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.template_path_var = tk.StringVar()
        template_entry = ttk.Entry(main_frame, textvariable=self.template_path_var, width=50)
        template_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(5, 5), pady=5)
        ttk.Button(main_frame, text="Browse", command=self.browse_template).grid(row=1, column=2, pady=5)
        
        # People list
        ttk.Label(main_frame, text="Select a person:").grid(row=2, column=0, sticky=tk.W, pady=(20, 5))
        
        # Create treeview for people list
        columns = ('Name', 'Vorname', 'PLZ', 'Ort', 'Geschäftsnummer')
        self.tree = ttk.Treeview(main_frame, columns=columns, show='headings', height=15)
        
        # Define headings
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(main_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Grid treeview and scrollbar
        self.tree.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        scrollbar.grid(row=3, column=2, sticky=(tk.N, tk.S), pady=5)
        
        # Populate treeview
        self.populate_tree()
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=4, column=0, columnspan=3, pady=20)
        
        ttk.Button(button_frame, text="Generate PDF", command=self.generate_pdf).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Refresh List", command=self.refresh_list).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Exit", command=self.root.quit).pack(side=tk.LEFT, padx=5)
        
        # Bind double-click event
        self.tree.bind('<Double-1>', self.on_double_click)
    
    def browse_template(self):
        """Browse for template PDF file"""
        filename = filedialog.askopenfilename(
            title="Select Template PDF",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        if filename:
            self.template_pdf_path = filename
            self.template_path_var.set(filename)
    
    def populate_tree(self):
        """Populate the treeview with people data"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Add people data
        for person in self.people_data:
            self.tree.insert('', 'end', values=(
                person.get('Name', ''),
                person.get('Vorname', ''),
                person.get('PLZ', ''),
                person.get('Ort', ''),
                person.get('Geschäftsnummer', '')
            ))
    
    def refresh_list(self):
        """Refresh the people list"""
        self.load_people_data()
        self.populate_tree()
        messagebox.showinfo("Info", "List refreshed successfully!")
    
    def on_double_click(self, event):
        """Handle double-click on treeview item"""
        self.generate_pdf()
    
    def get_selected_person(self):
        """Get the currently selected person"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a person from the list!")
            return None
        
        item = self.tree.item(selection[0])
        values = item['values']
        
        # Find the person in our data
        for person in self.people_data:
            if (person.get('Name', '') == values[0] and 
                person.get('Vorname', '') == values[1] and
                person.get('PLZ', '') == values[2]):
                return person
        
        return None
    
    def generate_pdf(self):
        """Generate filled PDF for selected person"""
        # Check if template is selected
        if not self.template_pdf_path or not os.path.exists(self.template_pdf_path):
            messagebox.showerror("Error", "Please select a valid template PDF file!")
            return
        
        # Get selected person
        person = self.get_selected_person()
        if not person:
            return
        
        try:
            # Create output filename
            output_filename = f"{person['Name']}_{person['Vorname']}_filled.pdf"
            output_path = filedialog.asksaveasfilename(
                title="Save filled PDF as",
                defaultextension=".pdf",
                initialfile=output_filename,
                filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
            )
            
            if not output_path:
                return
            
            # Fill the PDF
            self.fill_pdf_template(person, output_path)
            messagebox.showinfo("Success", f"PDF generated successfully!\nSaved as: {output_path}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error generating PDF: {str(e)}")
    
    def fill_pdf_template(self, person_data, output_path):
        """Fill the PDF template with person data"""
        # For this example, we'll create a simple PDF with the data
        # In a real implementation, you would use PyPDF2 or similar to fill form fields
        
        c = canvas.Canvas(output_path, pagesize=A4)
        width, height = A4
        
        # Title
        c.setFont("Helvetica-Bold", 16)
        c.drawString(50, height - 50, "Personendaten - Betreuungsverfahren")
        
        # Data fields
        c.setFont("Helvetica", 12)
        y_position = height - 100
        
        fields = [
            ("Name:", person_data.get('Name', '')),
            ("Vorname:", person_data.get('Vorname', '')),
            ("PLZ:", person_data.get('PLZ', '')),
            ("Straße:", person_data.get('Straße', '')),
            ("Ort:", person_data.get('Ort', '')),
            ("Amtsgericht:", person_data.get('Amtsgericht', '')),
            ("AG PLZ:", person_data.get('AG PLZ', '')),
            ("AG Ort:", person_data.get('AG Ort', '')),
            ("Geschäftsnummer:", person_data.get('Geschäftsnummer', '')),
            ("Betreungsverfahren:", person_data.get('Betreungsverfahren', ''))
        ]
        
        for label, value in fields:
            c.drawString(50, y_position, f"{label} {value}")
            y_position -= 25
        
        # Add a note about template usage
        c.setFont("Helvetica-Oblique", 10)
        c.drawString(50, y_position - 30, "Note: This is a generated PDF. For form filling, use a proper PDF form template.")
        
        c.save()

def main():
    root = tk.Tk()
    app = PDFFillerApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
