import uvicorn
from endpoints import memory
from fastapi import FastAPI

app = FastAPI()

app.include_router(memory.router)
# uvicorn.run(app)