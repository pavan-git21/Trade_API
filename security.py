from fastapi import Security, HTTPException
from fastapi.security import APIKeyHeader

API_TOKEN = "mysecrettoken"
api_key_header = APIKeyHeader(name="authorization", auto_error=False)

def verify_token(authorization: str = Security(api_key_header)):
    if not authorization:
        raise HTTPException(status_code=401, detail="Authorization header missing")
    
    token = authorization.replace("Bearer ", "").strip()
    
    if token != API_TOKEN:
        raise HTTPException(status_code=401, detail="Unauthorized")
    
    return True