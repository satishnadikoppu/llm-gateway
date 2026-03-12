import time

request_log = {}

MAX_REQUESTS = 5
WINDOW_SECONDS = 60


def is_rate_limited(client_id: str):

    now = time.time()

    if client_id not in request_log:
        request_log[client_id] = []

    # remove old requests
    request_log[client_id] = [
        t for t in request_log[client_id]
        if now - t < WINDOW_SECONDS
    ]

    if len(request_log[client_id]) >= MAX_REQUESTS:
        return True

    request_log[client_id].append(now)

    return False
