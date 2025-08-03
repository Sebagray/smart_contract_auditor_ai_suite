from fastapi import FastAPI, UploadFile, File
from auditor import analyze_contract

app = FastAPI()

@app.post("/audit/")
async def audit_contract(file: UploadFile = File(...)):
    content = await file.read()
    report = analyze_contract(content.decode())
    return {"audit_report": report}
