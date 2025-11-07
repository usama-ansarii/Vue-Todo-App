from fastapi import FastAPI
from routes.auth_routes import router as auth_router
from routes.todo_routes import router as todos_router
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

origins = ["http://localhost:8080"]

app.add_middleware(
    CORSMiddleware,
    allow_origins = origins,
    allow_credentials =True,
    allow_methods = ["*"],
    allow_headers = ["*"]
)

app.include_router(auth_router)
app.include_router(todos_router)

