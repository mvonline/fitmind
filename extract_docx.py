import zipfile
import xml.etree.ElementTree as ET
import sys
import os

def extract_text_from_docx(docx_path):
    try:
        with zipfile.ZipFile(docx_path, 'r') as z:
            xml_content = z.read('word/document.xml')
            tree = ET.fromstring(xml_content)
            ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
            texts = []
            for paragraph in tree.findall('.//w:p', ns):
                text_parts = []
                for run in paragraph.findall('.//w:t', ns):
                    if run.text:
                        text_parts.append(run.text)
                if text_parts:
                    texts.append("".join(text_parts))
            return "\n".join(texts)
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    files = ["FitMind_AI_Proposal.docx", "FitMind_Implementation_Plan.docx"]
    for path in files:
        if os.path.exists(path):
            content = extract_text_from_docx(path)
            output_path = path.replace(".docx", "_content.txt")
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"Extracted {path} to {output_path}")
        else:
            print(f"File not found: {path}")
