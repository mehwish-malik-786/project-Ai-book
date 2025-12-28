from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from fastapi import FastAPI, Request, Response
from src.config.settings import settings


# Initialize the limiter with storage URL from settings
limiter = Limiter(key_func=get_remote_address, default_limits=[settings.RATE_LIMIT])


def add_rate_limiting(app: FastAPI):
    """Add rate limiting to the FastAPI application."""
    app.state.limiter = limiter
    app.add_exception_handler(429, _rate_limit_exceeded_handler)