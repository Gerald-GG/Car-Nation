# =======================================
# File: Backend/utilis/cache.py
# Description: Simple caching utility (dictionary-based).
# Can be extended with Redis or Memcached later.
# =======================================

import time

_cache = {}
_cache_timeout = 300  # seconds (5 min)

def set_cache(key, value):
    """Store data in cache with a timestamp."""
    _cache[key] = {"value": value, "time": time.time()}

def get_cache(key):
    """Retrieve data if not expired, else None."""
    if key in _cache:
        if time.time() - _cache[key]["time"] < _cache_timeout:
            return _cache[key]["value"]
    return None
