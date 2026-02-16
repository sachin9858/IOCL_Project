from invoice_parser import parse_invoice_text
from pdf_extractor import extract_pdf_data
from header_parser import extract_patient_details

text_pages, tables = extract_pdf_data("../output/searchable.pdf")

# Extract header
patient_details = extract_patient_details(text_pages)
print(patient_details)

# rows = []
# for page in text_pages:
#     page_rows = parse_invoice_text(text_pages)
#     rows.extend(page_rows)

# for r in rows:
#     print(r)