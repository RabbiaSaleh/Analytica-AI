import pandas as pd
import PyPDF2
import os
from utils.logger import Logger

class FileLoader:
    """Handle loading of multiple file formats"""
    
    def __init__(self):
        self.logger = Logger()
        self.supported_formats = ['.csv', '.xlsx', '.xls', '.txt', '.pdf']
    
    def load_file(self, file_path):
        """Load file based on extension"""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        
        file_ext = os.path.splitext(file_path)[1].lower()
        
        if file_ext not in self.supported_formats:
            raise ValueError(f"Unsupported file format: {file_ext}")
        
        self.logger.info(f"Loading file: {file_path}")
        
        if file_ext == '.csv':
            return self._load_csv(file_path)
        elif file_ext in ['.xlsx', '.xls']:
            return self._load_excel(file_path)
        elif file_ext == '.txt':
            return self._load_txt(file_path)
        elif file_ext == '.pdf':
            return self._load_pdf(file_path)
    
    def _load_csv(self, file_path):
        """Load CSV file"""
        try:
            df = pd.read_csv(file_path)
            self.logger.info(f"CSV loaded successfully: {df.shape[0]} rows, {df.shape[1]} columns")
            return df
        except Exception as e:
            self.logger.error(f"Error loading CSV: {str(e)}")
            try:
                df = pd.read_csv(file_path, encoding='latin-1')
                self.logger.info(f"CSV loaded with latin-1 encoding: {df.shape[0]} rows, {df.shape[1]} columns")
                return df
            except Exception as e2:
                raise Exception(f"Failed to load CSV: {str(e2)}")
    
    def _load_excel(self, file_path):
        """Load Excel file"""
        try:
            df = pd.read_excel(file_path)
            self.logger.info(f"Excel loaded successfully: {df.shape[0]} rows, {df.shape[1]} columns")
            return df
        except Exception as e:
            self.logger.error(f"Error loading Excel: {str(e)}")
            raise Exception(f"Failed to load Excel: {str(e)}")
    
    def _load_txt(self, file_path):
        """Load TXT file (assuming tab or comma separated)"""
        try:
            df = pd.read_csv(file_path, sep='\t')
            if df.shape[1] == 1:
                df = pd.read_csv(file_path, sep=',')
            if df.shape[1] == 1:
                df = pd.read_csv(file_path, sep=';')
            self.logger.info(f"TXT loaded successfully: {df.shape[0]} rows, {df.shape[1]} columns")
            return df
        except Exception as e:
            self.logger.error(f"Error loading TXT: {str(e)}")
            raise Exception(f"Failed to load TXT: {str(e)}")
    
    def _load_pdf(self, file_path):
        """Load PDF file and extract text (basic implementation)"""
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text_data = []
                
                for page_num in range(len(pdf_reader.pages)):
                    page = pdf_reader.pages[page_num]
                    text = page.extract_text()
                    text_data.append({
                        'page': page_num + 1,
                        'content': text.strip()
                    })
                
                df = pd.DataFrame(text_data)
                self.logger.info(f"PDF loaded successfully: {len(pdf_reader.pages)} pages")
                return df
        except Exception as e:
            self.logger.error(f"Error loading PDF: {str(e)}")
            raise Exception(f"Failed to load PDF: {str(e)}")
    
    def is_supported(self, file_path):
        """Check if file format is supported"""
        file_ext = os.path.splitext(file_path)[1].lower()
        return file_ext in self.supported_formats
