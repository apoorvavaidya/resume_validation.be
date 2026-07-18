import os

class Config:
    UPLOAD_FOLDER = os.path.join(os.getcwd(), "storage")
    ALLOWED_EXTENSIONS = {"pdf", "png", "jpg", "jpeg"}
    