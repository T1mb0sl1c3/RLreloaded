import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv
import os
import PyPDF2
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import tempfile

class PDFFormFiller:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF Form Filler - Person Selection")
        self.root.geometry("900x700")
        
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
        main_frame.rowconfigure(2, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="PDF Form Filler - Person Selection", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Template PDF selection
        ttk.Label(main_frame, text="Template PDF:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.template_path_var = tk.StringVar()
        template_entry = ttk.Entry(main_frame, textvariable=self.template_path_var, width=60)
        template_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(5, 5), pady=5)
        ttk.Button(main_frame, text="Browse", command=self.browse_template).grid(row=1, column=2, pady=5)
        
        # People list
        ttk.Label(main_frame, text="Select a person:").grid(row=2, column=0, sticky=(tk.W, tk.N), pady=(20, 5))
        
        # Create treeview for people list
        columns = ('Name', 'Vorname', 'PLZ', 'Ort', 'Geschäftsnummer', 'Betreungsverfahren')
        self.tree = ttk.Treeview(main_frame, columns=columns, show='headings', height=12)
        
        # Define headings and column widths
        column_widths = {'Name': 100, 'Vorname': 100, 'PLZ': 80, 'Ort': 120, 'Geschäftsnummer': 120, 'Betreungsverfahren': 200}
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=column_widths.get(col, 100))
        
        # Add scrollbars
        v_scrollbar = ttk.Scrollbar(main_frame, orient=tk.VERTICAL, command=self.tree.yview)
        h_scrollbar = ttk.Scrollbar(main_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Grid treeview and scrollbars
        self.tree.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        v_scrollbar.grid(row=3, column=2, sticky=(tk.N, tk.S), pady=5)
        h_scrollbar.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=0)
        
        # Populate treeview
        self.populate_tree()
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=5, column=0, columnspan=3, pady=20)
        
        ttk.Button(button_frame, text="Generate PDF", command=self.generate_pdf).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Create Sample Template", command=self.create_sample_template).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Refresh List", command=self.refresh_list).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Exit", command=self.root.quit).pack(side=tk.LEFT, padx=5)
        
        # Bind events
        self.tree.bind('<Double-1>', self.on_double_click)
        self.tree.bind('<Button-1>', self.on_single_click)
    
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
                person.get('Geschäftsnummer', ''),
                person.get('Betreungsverfahren', '')
            ))
    
    def refresh_list(self):
        """Refresh the people list"""
        self.load_people_data()
        self.populate_tree()
        messagebox.showinfo("Info", "List refreshed successfully!")
    
    def on_single_click(self, event):
        """Handle single click on treeview item"""
        selection = self.tree.selection()
        if selection:
            item = self.tree.item(selection[0])
            values = item['values']
            print(f"Selected: {values[0]} {values[1]}")
    
    def on_double_click(self, event):
        """Handle double-click on treeview item"""
        self.generate_pdf()
    
    def get_selected_person(self):
        """Get the currently selected person"""
        selection = self.tree.selection()
        if not selection:
            print("No selection in treeview")
            messagebox.showwarning("Warning", "Please select a person from the list!")
            return None
        
        item = self.tree.item(selection[0])
        values = item['values']
        print(f"Selected values: {values}")
        
        # Find the person in our data
        for person in self.people_data:
            if (person.get('Name', '') == values[0] and 
                person.get('Vorname', '') == values[1] and
                person.get('PLZ', '') == values[2]):
                print(f"Found person: {person.get('Name', '')} {person.get('Vorname', '')}")
                return person
        
        print("Person not found in data")
        return None
    
    def create_sample_template(self):
        """Create a sample PDF template with form fields"""
        filename = filedialog.asksaveasfilename(
            title="Save Sample Template",
            defaultextension=".pdf",
            initialfile="sample_template.pdf",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                self.create_pdf_template(filename)
                messagebox.showinfo("Success", f"Sample template created: {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Error creating template: {str(e)}")
    
    def create_pdf_template(self, filename):
        """Create a PDF template with form fields"""
        c = canvas.Canvas(filename, pagesize=A4)
        width, height = A4
        
        # Title
        c.setFont("Helvetica-Bold", 16)
        c.drawString(50, height - 50, "Betreuungsverfahren - Formular")
        
        # Form fields (as text for now - in a real implementation you'd use form fields)
        c.setFont("Helvetica", 12)
        y_position = height - 100
        
        fields = [
            ("Name:", "_________________"),
            ("Vorname:", "_________________"),
            ("PLZ:", "_________________"),
            ("Straße:", "_________________"),
            ("Ort:", "_________________"),
            ("Amtsgericht:", "_________________"),
            ("AG PLZ:", "_________________"),
            ("AG Ort:", "_________________"),
            ("Geschäftsnummer:", "_________________"),
            ("Betreungsverfahren:", "_________________")
        ]
        
        for label, placeholder in fields:
            c.drawString(50, y_position, f"{label} {placeholder}")
            y_position -= 30
        
        c.save()
    
    def generate_pdf(self):
        """Generate filled PDF for selected person"""
        print("generate_pdf() called")
        
        # Check if template is selected
        if not self.template_pdf_path or not os.path.exists(self.template_pdf_path):
            print("No template selected, using fallback method")
            # Don't require template for now - use fallback method
            # messagebox.showerror("Error", "Please select a valid template PDF file!")
            # return
        
        # Get selected person
        person = self.get_selected_person()
        if not person:
            print("No person selected")
            return
        
        print(f"Selected person: {person.get('Name', '')} {person.get('Vorname', '')}")
        
        try:
            # Create output filename
            output_filename = f"{person['Name']}_{person['Vorname']}_filled.pdf"
            print(f"Output filename: {output_filename}")
            
            output_path = filedialog.asksaveasfilename(
                title="Save filled PDF as",
                defaultextension=".pdf",
                initialfile=output_filename,
                filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
            )
            
            if not output_path:
                print("User cancelled save dialog")
                return
            
            print(f"Saving to: {output_path}")
            
            # Fill the PDF
            self.fill_pdf_with_data(person, output_path)
            messagebox.showinfo("Success", f"PDF generated successfully!\nSaved as: {output_path}")
            print("PDF generation completed successfully")
            
        except Exception as e:
            print(f"Error in generate_pdf: {e}")
            messagebox.showerror("Error", f"Error generating PDF: {str(e)}")
    
    def fill_pdf_with_data(self, person_data, output_path):
        """Fill the PDF template with person data using overlay method"""
        print("fill_pdf_with_data() called")
        
        # If no template is selected, use fallback method
        if not self.template_pdf_path or not os.path.exists(self.template_pdf_path):
            print("No template available, using fallback method")
            self.create_filled_pdf_fallback(person_data, output_path)
            return
        
        try:
            print(f"Using template: {self.template_pdf_path}")
            # Read the template PDF
            with open(self.template_pdf_path, 'rb') as template_file:
                template_reader = PyPDF2.PdfReader(template_file)
                template_writer = PyPDF2.PdfWriter()
                
                # Get the first page
                page = template_reader.pages[0]
                
                # Create overlay with data
                overlay_pdf = self.create_overlay_pdf(person_data)
                
                # Merge overlay with template
                page.merge_page(overlay_pdf.pages[0])
                template_writer.add_page(page)
                
                # Write the result
                with open(output_path, 'wb') as output_file:
                    template_writer.write(output_file)
                print("Template-based PDF created successfully")
                    
        except Exception as e:
            print(f"Template method failed: {e}, using fallback")
            # Fallback: create a new PDF with the data
            self.create_filled_pdf_fallback(person_data, output_path)
    
    def create_overlay_pdf(self, person_data):
        """Create an overlay PDF with the person data"""
        # Create a temporary PDF with the data
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.pdf')
        temp_file.close()
        
        c = canvas.Canvas(temp_file.name, pagesize=A4)
        width, height = A4
        
        # Set font and position data
        c.setFont("Helvetica", 12)
        y_position = height - 100
        
        # Data fields with positions (adjust these based on your template)
        field_positions = {
            'Name': (200, height - 130),
            'Vorname': (200, height - 160),
            'PLZ': (200, height - 190),
            'Straße': (200, height - 220),
            'Ort': (200, height - 250),
            'Amtsgericht': (200, height - 280),
            'AG PLZ': (200, height - 310),
            'AG Ort': (200, height - 340),
            'Geschäftsnummer': (200, height - 370),
            'Betreungsverfahren': (200, height - 400)
        }
        
        # Draw the data
        for field, (x, y) in field_positions.items():
            value = person_data.get(field, '')
            c.drawString(x, y, str(value))
        
        c.save()
        
        # Read the created PDF
        with open(temp_file.name, 'rb') as f:
            overlay_reader = PyPDF2.PdfReader(f)
        
        # Clean up temp file
        os.unlink(temp_file.name)
        
        return overlay_reader
    
    def create_filled_pdf_fallback(self, person_data, output_path):
        """Fallback method to create a filled PDF"""
        print("create_filled_pdf_fallback() called")
        print(f"Creating PDF at: {output_path}")
        
        try:
            c = canvas.Canvas(output_path, pagesize=A4)
            width, height = A4
            
            # Title
            c.setFont("Helvetica-Bold", 16)
            c.drawString(50, height - 50, "Betreuungsverfahren - Ausgefüllt")
            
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
            
            c.save()
            print("Fallback PDF created successfully")
            
        except Exception as e:
            print(f"Error in fallback method: {e}")
            raise

def main():
    root = tk.Tk()
    app = PDFFormFiller(root)
    root.mainloop()

if __name__ == "__main__":
    main()
