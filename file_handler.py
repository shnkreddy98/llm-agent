from pathlib import Path
from PyPDF2 import PdfReader

class FileHandler():

    def __init__(self, path: Path):
        self.path = path

    def read(self):
        """Handler to read different types of files"""
        # TODO: docx, audio/video
        # DONE: pdf, txt, json, md, yaml

        if self.path.is_file:
            if self.path.suffix == '.pdf':
                content = ''
                reader = PdfReader(self.path)
                for page in reader.pages:
                    content += f'\n{page.extract_text()}'

                return content

            else:
                with open(self.path, 'r') as f:
                    return f.read()

if __name__ == "__main__":
    file = Path('./sample_games.json')
    handler = FileHandler(file)
    print(handler.read())
