from fastapi import FastAPI
from scripts.automation_test_agent import run
app = FastAPI()

@app.get("/infer")
def infer():
    result = run()
    return {"answers": result}