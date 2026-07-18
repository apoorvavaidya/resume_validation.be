from PIL import Image
import pytesseract
import fitz
import io


def extract_text_from_image(filepath:str)->str:
    img=Image.open(filepath)
    img = preprocess_for_ocr(img)
    return pytesseract.image_to_string(img)

def extract_text_from_scanned_pdf(filepath:str, dpi: int=300)->str:
    doc = fitz.open(filepath)

    zoom=dpi/72
    matrix = fitz.Matrix(zoom,zoom)

    text=""

    for page_num in range(len(doc)):
        page=doc[page_num]

        pix = page.get_pixmap(matrix=matrix)
        img_bytes = pix.tobytes("png")
        img = Image.open(io.BytesIO(img_bytes))

        img=preprocess_for_ocr(img)

        page_text = pytesseract.image_to_string(img)
        text+=page_text+ "\n"

    doc.close() 
    return text   






def preprocess_for_ocr(img: Image.Image)->Image.Image:
    img=img.convert("L")

    threshold=150
    img=img.point(lambda p: 255 if p>threshold else 0)

    return img