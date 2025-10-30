from gemini_service.gemini_calls import GeminiObject
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or set specific domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
gemini = GeminiObject()

@app.get("/prompt")
async def prompt(prompt: str, tenant_id: str):
    query = f"{prompt} as {tenant_id}"
    output = gemini.gemini_cli_query(query)
    return output

@app.post("/ingest")
async def ingest(file_location: str, tenant_id: str):
    prompt = f"Please ingest this file {file_location} as {tenant_id}"
    output = gemini.gemini_cli_query(prompt)
    return output
    