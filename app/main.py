from fastapi import FastAPI
import uvicorn
from app.routers import health
from app.middleware.rate_limit import RateLimitMiddleware

app = FastAPI()

app.include_router(health.router)
app.add_middleware(RateLimitMiddleware)

@app.get("/")
async def root():
    return {"message": "Hello World"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
    