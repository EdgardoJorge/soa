from fastapi import FastAPI
from .apis import persona_api

app = FastAPI()
app.include_router(persona_api.router)