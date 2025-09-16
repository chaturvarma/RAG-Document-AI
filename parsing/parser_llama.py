import os
from llama_parse import LlamaParse

class Parser:
    def __init__(self, documents_path, api_key):
        self.documents_path = documents_path
        self.parser = LlamaParse(api_key=api_key, verbose=True)

    def load_pdfs(self):
        pdf_files = [f for f in os.listdir(self.documents_path) if f.endswith('.pdf')]
        return pdf_files

    def parse_pdf(self, filename):
        file_path = os.path.join(self.documents_path, filename)
        try:
            with open(file_path, "rb") as f:
                documents = self.parser.load_data(f, extra_info={"file_name": filename})

            combined_text = "\n".join(doc.text for doc in documents)
            return combined_text
        except Exception as e:
            print(f"Error parsing {filename}: {e}")
            return ""