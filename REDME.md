# common commands
my_env\Scripts\activate
deactivate

ocrmypdf -v 1 "C:\Users\Sachin yadav\Desktop\Python\IOCL_Project\assets\Apollo_Bill.pdf" "C:\Users\Sachin yadav\Desktop\Python\IOCL_Project\src\searchable.pdf"

# Logic of project

scanned Image PDF
    ↓
OCR (ocrmypdf)
    ↓
searchable PDF
    ↓
Extract tables (pdfplumber)
    ↓
Structed JSON
    ↓
Analytics (pandas)


├── src/
│   │
│   ├── main.py            # Runs full pipeline
│   │
│   ├── ocr_engine.py       # Convert scanned PDF → searchable PDF
│   │
│   ├── pdf_extractor.py # Extract text + tables from PDF
│   │
│   ├── data_parser.py     Raw tables → Structured invoice rowsextracted data
│   │
│   ├── json_builder.py    # Convert structured data → JSON
│   │
│   ├── analytics_engine.py # Analytics using pandas
│   │
│   └── utils.py           # Common helper functions
    


// I have install Tesseract-ocr application on my pc directly and have make its environment varible in system in path
// i will use it in my python project
tesseract --version
# system commad of ocrmypdf



// I have install Ghostscript application and add my environment varible in system path
gswin64c --version


pip install ocrmypdf
// this will create (image).pdf -> to searchable /readable pdf


pip install pdfplumber
pdfplumber can data from pdf

Tesseract OCR → to read text from images
Ghostscript / gswin64c → to rebuild and optimize the PDF

*** qrcode[pil] , pdf2image, pillow, pytesseract not needed *** 

# Total installed libraries
1. pip install qrcode[pil]
2. pip install pytesseract pdf2image pillow
2. pip install ocrmypdf
3. pip install pdfplumber
4. pip install pandas
5. # tesseract outsource
6. # gswin64c outsource
