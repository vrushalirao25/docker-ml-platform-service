from fastapi import FastAPI
from pydantic import BaseModel
from model import predict
import redis
import logging

# -------------------------------
# Logging setup
# -------------------------------
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# -------------------------------
# FastAPI app
# -------------------------------
app = FastAPI()

# -------------------------------
# Input schema (validation)
# -------------------------------


class InputData(BaseModel):
    a: int
    b: int


# -------------------------------
# Redis connection (safe)
# -------------------------------
try:
    r = redis.Redis(host='redis', port=6379, decode_responses=True)
    r.ping()
    logger.info("Connected to Redis")
except Exception as e:
    logger.warning(f"Redis connection failed: {e}")
    r = None

# -------------------------------
# Health endpoint
# -------------------------------


@app.get("/health")
def health():
    return {"status": "ok"}

# -------------------------------
# Prediction endpoint
# -------------------------------


@app.post("/predict")
def predict_api(data: InputData):
    data_dict = data.dict()
    key = str(data_dict)

    logger.info(f"Received request: {data_dict}")

    # Try cache
    if r:
        try:
            if r.exists(key):
                logger.info("Cache hit")
                return {"prediction": r.get(key), "cached": True}
        except Exception as e:
            logger.warning(f"Redis read failed: {e}")

    # Run model
    result = predict(data_dict)

    if result == "Invalid input":
        logger.error("Invalid input received")
        return {"error": "Invalid input format"}

    # Store in cache
    if r:
        try:
            r.set(key, result)
            logger.info("Cache miss - stored result")
        except Exception as e:
            logger.warning(f"Redis write failed: {e}")

    return {"prediction": result, "cached": False}
