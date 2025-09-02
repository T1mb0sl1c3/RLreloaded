from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

def create_sample_template():
    """Create a sample PDF template for testing"""
    filename = "sample_template.pdf"
    
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4
    
    # Title
    c.setFont("Helvetica-Bold", 18)
    c.drawString(50, height - 50, "BETREUUNGSVERFAHREN - FORMULAR")
    
    # Subtitle
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 80, "Bitte füllen Sie alle Felder aus:")
    
    # Form fields with labels and lines
    c.setFont("Helvetica", 12)
    y_position = height - 120
    
    fields = [
        ("Name:", 50, y_position),
        ("Vorname:", 50, y_position - 30),
        ("PLZ:", 50, y_position - 60),
        ("Straße:", 50, y_position - 90),
        ("Ort:", 50, y_position - 120),
        ("Amtsgericht:", 50, y_position - 150),
        ("AG PLZ:", 50, y_position - 180),
        ("AG Ort:", 50, y_position - 210),
        ("Geschäftsnummer:", 50, y_position - 240),
        ("Betreungsverfahren:", 50, y_position - 270)
    ]
    
    # Draw labels and lines
    for label, x, y in fields:
        c.drawString(x, y, label)
        # Draw a line for filling
        c.line(x + 120, y - 5, x + 400, y - 5)
    
    # Add some instructions
    c.setFont("Helvetica-Oblique", 10)
    c.drawString(50, y_position - 320, "Hinweis: Dieses Formular kann mit dem PDF Filler Tool ausgefüllt werden.")
    
    c.save()
    print(f"Sample template created: {filename}")

if __name__ == "__main__":
    create_sample_template()
