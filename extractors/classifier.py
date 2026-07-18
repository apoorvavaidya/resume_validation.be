import os

PDF_EXTENSIONS = {".pdf"}
IMAGE_EXTENSIONS = {".png",".jpg", ".jpeg"}

def get_file_type(filepath:str)->str:
    ext = os.path.splitext(filepath)[1].lower()

    if ext in PDF_EXTENSIONS:
        return "pdf"
    elif ext in IMAGE_EXTENSIONS:
        return "image"
    else:
        return "unsupported"    


def classify_and_extract(filepath:str)->str:
    file_type=get_file_type(filepath)

    if file_type=="pdf":
        from extractors.pdf_extractor import extract_text_from_pdf
        text=extract_text_from_pdf(filepath)

        if not text.strip():
            from extractors.ocr_extractor import extract_text_from_scanned_pdf
            text = extract_text_from_scanned_pdf(filepath)

        return text

    elif file_type=="image":
        from extractors.ocr_extractor import extract_text_from_image
        return extract_text_from_image(filepath)

    else:
        raise ValueError(f"Unsupported file type: {filepath}")        