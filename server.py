from fastapi import FastAPI
from pydantic import BaseModel
import sys
import os

# Add tools directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'tools'))
import java_to_playwright

app = FastAPI()

class ConversionRequest(BaseModel):
    source_code: str
    output_language: str

@app.post("/convert")
async def convert_code(request: ConversionRequest):
    try:
        result = java_to_playwright.convert(request.source_code)
        return {"converted_code": result, "status": "success", "logs": ["Conversion completed"]}
    except Exception as e:
        return {"converted_code": "", "status": "error", "logs": [str(e)]}

@app.get("/health")
async def health():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
