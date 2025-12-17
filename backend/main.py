from fastapi import FastAPI
from contextlib import asynccontextmanager

# Description from our Design Proposal
description = """
Sensemore Wallet API
High-performance backend for the Sensemore Digital Wallet.
"""

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Initialize DB tables, etc.
    print("Sensemore Wallet Backend Started 🚀")
    yield
    # Shutdown
    print("Sensemore Wallet Backend Stopped 🛑")

app = FastAPI(
    title="Sensemore Wallet API",
    description=description,
    version="0.1.0",
    lifespan=lifespan
)

@app.get("/")
async def root():
    return {"message": "Welcome to Sensemore Wallet API", "status": "online"}

# Placeholder for future routers
# app.include_router(auth.router)
# app.include_router(wallet.router)
