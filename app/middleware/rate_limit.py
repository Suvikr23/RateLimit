from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response

LIMIT = 5
request_count = {}

class RateLimitMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        rate_limit_key = f"rate_limit:{request.client.host}:{request.url.path}"
        request_count[rate_limit_key] = request_count.get(rate_limit_key, 0) + 1
        if request_count[rate_limit_key] > LIMIT:
            return Response(status_code=429, content="Rate limit exceeded", headers={"Retry-After": "1"})
        print(f"Rate limiting key: {rate_limit_key}, request count: {request_count[rate_limit_key]}")
        response = await call_next(request)
        return response
