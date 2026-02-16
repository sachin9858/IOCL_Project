import pdfplumber

def extract_pdf_data(pdf_path):
    extracted_text = []
    extracted_tables = []
    with pdfplumber.open(pdf_path) as pdf:
        for page_number, page in enumerate(pdf.pages, start=1):
            print(f"\nProcessing Page {page_number}")

            # Extract text
            text = page.extract_text()
            if(text):
                extracted_text.append(text)
            
            # extract tables
            tables = page.extract_tables()
            for table in tables:
                extracted_tables.append(table)
                
    return extracted_text, extracted_tables


# text, tables = extract_pdf_data("../output/searchable.pdf")

# print("\n=== TEXT ===")
# for t in text:
#     print(t)

# print("\n=== TABLES ===")
# for table in tables:
#     for row in table:
#         print(row)

