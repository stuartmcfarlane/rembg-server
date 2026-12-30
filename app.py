from typing import Annotated
from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse, FileResponse
from fastapi.encoders import jsonable_encoder
import base64
from rembg import new_session, remove
import os

app = FastAPI()

UPLOAD_DIR = r"./data"

# Named rather than left to rembg, whose default moved from u2net to bria-rmbg:
# a 1 GB model with different results.
MODEL = "u2net"

os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.post("/file")
async def process_file(file: Annotated[bytes, File()]):
    print(">file", len(file))

    input_filename = 'input'
    input_path = os.path.join(UPLOAD_DIR, input_filename)
    output_filename = input_filename + '.png'
    output_path = os.path.join(UPLOAD_DIR, output_filename)

    with open(input_path, "wb") as f:
        f.write(file)

    with open(input_path, 'rb') as i:
        with open(output_path, 'wb') as o:
            input = i.read()
            output = remove(input, session=new_session(MODEL))
            o.write(output)

    print("<file")
    return FileResponse(output_path, media_type='image/png')

if __name__ == "__main__":
    import uvicorn
    from dotenv import load_dotenv

    # The port comes from .env beside this file, so every instance on a host
    # can run the same command and still listen on its own port.
    load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))

    # Loopback only: there is no authentication here, and the one caller,
    # image-bucket, runs on the same host.
    uvicorn.run(app, host="127.0.0.1", port=int(os.environ.get("PORT", "3001")))
