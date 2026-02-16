import re

def parse_invoice_text(text_pages):
    structured_rows = []

    for page_text in text_pages:
        lines = page_text.split("\n")

        for line in lines:
            line = line.strip()

            # Regex pattern:
            # service_no | service_name | date | qty | tariff | discount | amount
            pattern = r"^(\d+)\s+(.+?)\s+(\d{1,2}[-/]\d{1,2}[-/]\d{2,4})\s+(\d+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)$"

            match = re.match(pattern, line)

            if match:
                row = {
                    "service_no": int(match.group(1)),
                    "service_name": match.group(2),
                    "date": match.group(3),
                    "quantity": int(match.group(4)),
                    "tariff": float(match.group(5)),
                    "discount": float(match.group(6)),
                    "amount": float(match.group(7)),
                }

                structured_rows.append(row)
    return structured_rows







