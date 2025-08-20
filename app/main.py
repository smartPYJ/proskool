from fastapi import FastAPI
from .routers import generate as gen

app = FastAPI(
    title="welcome to Proskool AI Grading and comment generator",
    description="This API generates student report comments using AI based on their scores and grades.",
    version="1.0.0",
)


app.include_router(gen.router)

@app.get("/")
def read_root():
    return {"message": " welcome to Proskool AI Grading and comment generator"}
