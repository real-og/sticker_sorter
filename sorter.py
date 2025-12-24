import re
import sys
import fitz 



def extract_code_4(text: str) -> str:
    # Берём последнее вхождение ровно 4 цифр (с ведущими нулями тоже ок)
    m = re.findall(r"\b\d{4}\b", text)
    if not m:
        return None
    return m[-1]


out_file_name = 'stickers_sorted.pdf'

def sort_stickers(file_name):
    doc = fitz.open(file_name)

    pages = []
    for i in range(len(doc)):
        code = extract_code_4(doc[i].get_text("text"))
        if code is None:
            raise RuntimeError(f"Page {i+1}: не нашёл 4-значный код")
        pages.append((int(code), i))  

    pages.sort(key=lambda x: x[0])

    newdoc = fitz.open()

    for _, idx in pages:
        newdoc.insert_pdf(doc, from_page=idx, to_page=idx)

    newdoc.save(out_file_name, garbage=4, clean=1, deflate=1, deflate_images=1, deflate_fonts=1, use_objstms=1, compression_effort=9)
    return True




