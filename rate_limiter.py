import time
from collections import defaultdict
from fastapi import Request, HTTPException

request_counts = defaultdict(list)

def rate_limit(request: Request):
    client_ip = request.client.host
    now = time.time()
    window_start = now - 60  

  
    request_counts[client_ip] = [
        t for t in request_counts[client_ip] if t > window_start
    ]

    if len(request_counts[client_ip]) >= 5: 
        raise HTTPException(status_code=429, detail="Rate limit exceeded. Try after 60 seconds.")

    request_counts[client_ip].append(now)