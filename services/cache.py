cache_store = {}


def get_cached_response(key: str):
    return cache_store.get(key)


def set_cached_response(key: str, value):
    cache_store[key] = value
