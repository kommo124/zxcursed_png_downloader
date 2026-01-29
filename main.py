import mimetypes
from fastapi import FastAPI
from fastapi.responses import FileResponse

app = FastAPI()


@app.get("/")
def root():
    return FileResponse("public/4444.jpg",
                        filename="cursed.jpg",
                        media_type="application/octet-stream")