# Task  for(01/04/2026)

# Task Name: Add PDF Upload Support

# Question:Add PDF upload support, extract text from PDF and analyze.

import PyPDF2

# Open PDF file
file = open("sample.pdf", "rb")

# Create reader object
reader = PyPDF2.PdfReader(file)

text = ""

# Extract text from all pages
for page in reader.pages:
    text += page.extract_text()

print("Extracted Text:\n")
print(text)

file.close()