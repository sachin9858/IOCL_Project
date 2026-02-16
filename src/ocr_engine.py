import subprocess

def run_ocr_cli(input_pdf,output_pdf):
    command = ["ocrmypdf",'-v',"1",input_pdf,output_pdf]

    result = subprocess.run(command, capture_output=True, text=True)

    if result.returncode == 0:
        print("OCR Successful")
    else:
        print("OCR failed")
        print(result.stderr)

input_pdf = r"C:\Users\Sachin yadav\Desktop\Python\IOCL_Project\assets\Apollo_Bill.pdf"
output_pdf = r"C:\Users\Sachin yadav\Desktop\Python\IOCL_Project\output\searchable.pdf"

run_ocr_cli(input_pdf, output_pdf)










# Normal code using intalled library

# import ocrmypdf
# import pdfplumber

# input_pdf = "../assets/Apollo_Bill.pdf"
# output_pdf = "searchable.pdf"

# def run_ocr(input_pdf,output_pdf):
#     try:
#         print("Running OCR...")
#         ocrmypdf.ocr(input_pdf,output_pdf,force_ocr=True,rotate_pages=True,deskew=True,optimeze=1,progress_bar=True)
#         print("OCR completed Successfully")
#     except Exception as e:
#         print("OCR failed: ",e)

# def is_searchable(input_pdf):
#     try:
#         # check if pdf already has text layer
#         with pdfplumber.open(input_pdf) as pdf:
#             for page in pdf.pages:
#                 text = page.extract_text()
#                 if text and text.strip():
#                     return True
#         return False
    
#     except Exception as e:
#         print("Error checking text layer:",e)


# if(is_searchable(input_pdf)):
#     print("PDF is searchable, don not need of OCR")
# else:
#     print("PDF is Not searchable")
#     run_ocr(input_pdf,output_pdf)
