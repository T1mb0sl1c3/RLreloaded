# PDF Filler Application

A Python application that allows you to select people from a CSV file and generate filled PDF documents based on a template.

## Features

- **CSV Data Management**: Load and display people data from a CSV file
- **Interactive GUI**: User-friendly interface built with tkinter
- **PDF Generation**: Fill PDF templates with person data
- **Template Support**: Use existing PDF templates or create new ones
- **Data Fields**: Supports all required fields (Name, Vorname, PLZ, Straße, Ort, Amtsgericht, AG PLZ, AG Ort, Geschäftsnummer, Betreungsverfahren)

## Files

- `pdf_form_filler.py` - Main application with advanced PDF form filling
- `pdf_filler_app.py` - Basic application with simple PDF generation
- `people_data.csv` - CSV file containing person data
- `sample_template.pdf` - Sample PDF template for testing
- `create_template.py` - Script to create sample templates
- `requirements.txt` - Python dependencies

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Running the Application

1. **Start the main application:**
```bash
python pdf_form_filler.py
```

2. **Or run the basic version:**
```bash
python pdf_filler_app.py
```

### Using the Application

1. **Select Template PDF**: Click "Browse" to select your PDF template
2. **Select Person**: Click on a person from the list (or double-click for quick selection)
3. **Generate PDF**: Click "Generate PDF" to create the filled document
4. **Save**: Choose where to save the filled PDF

### Creating Templates

1. **Use the built-in template creator**: Click "Create Sample Template" in the application
2. **Or run the template script**: `python create_template.py`

## CSV Data Format

The CSV file should contain the following columns:
- Name
- Vorname
- PLZ
- Straße
- Ort
- Amtsgericht
- AG PLZ
- AG Ort
- Geschäftsnummer
- Betreungsverfahren

## Customization

### Adding More People

Edit `people_data.csv` to add more people:
```csv
Name,Vorname,PLZ,Straße,Ort,Amtsgericht,AG PLZ,AG Ort,Geschäftsnummer,Betreungsverfahren
NewPerson,FirstName,12345,NewStreet,NewCity,NewCourt,54321,NewCourtCity,999/2024,NewProcedure
```

### Customizing PDF Templates

1. Create your own PDF template with form fields
2. Adjust the field positions in the `fill_pdf_with_data` method
3. Modify the `field_positions` dictionary to match your template

## Troubleshooting

### Common Issues

1. **"Module not found" errors**: Run `pip install -r requirements.txt`
2. **CSV file not found**: Ensure `people_data.csv` is in the same directory
3. **PDF generation fails**: Check that the template PDF is valid and accessible

### PDF Template Requirements

- The application works best with PDFs that have consistent field positions
- For best results, use the sample template as a starting point
- Form fields should be positioned where the data will be overlaid

## Technical Details

- **GUI Framework**: tkinter (built into Python)
- **PDF Processing**: PyPDF2 for PDF manipulation
- **PDF Generation**: ReportLab for creating PDFs
- **Data Format**: CSV with UTF-8 encoding

## License

This project is provided as-is for educational and personal use.
