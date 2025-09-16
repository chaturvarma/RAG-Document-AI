import os
from docling_parse.pdf_parser import DoclingPdfParser
from docling_core.types.doc.page import TextCellUnit

class Parser:
    def __init__(self, documents_path):
        self.documents_path = documents_path
        self.parser = DoclingPdfParser()

    def load_pdfs(self):
        pdf_files = []
        
        for f in os.listdir(self.documents_path):
            if f.endswith('.pdf'):
                pdf_files.append(f)
                
        return pdf_files

    def parse_pdf(self, filename):
        file_path = os.path.join(self.documents_path, filename)
        try:
            pdf_doc = self.parser.load(path_or_stream=file_path)

            combined_text = []

            for page_no, page in pdf_doc.iterate_pages():
                page_text = "\n".join(
                    cell.text for cell in page.iterate_cells(unit_type=TextCellUnit.LINE)
                )
                combined_text.append(page_text)

            return "\n\n".join(combined_text)
        except Exception as e:
            print(f"Error parsing {filename}: {e}")
            return ""