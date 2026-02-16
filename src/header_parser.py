import re

def extract_patient_details(text_pages):
    patient_data = {}

    full_text = "\n".join(text_pages)

    patterns = {
        "patient_name": r"Patient Name\s*:\s*(.+)",
        "patient_id": r"Patient ID\s*:\s*(.+)",
        "age_sex": r"Age\s*/\s*Sex\s*:\s*(.+)",
        "date": r"Date\s*:\s*(.+)",
        "doctor": r"Doctor\s*:\s*(.+)"
    }

    for key, pattern in patterns.items():
        match = re.search(pattern, full_text, re.IGNORECASE)
        if match:
            patient_data[key] = match.group(1).strip()

    return patient_data
