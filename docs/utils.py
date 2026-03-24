import redis
from functools import wraps

# Configuration for Redis connection
REDIS_CONFIG = {
    'host': 'localhost',
    'port': 6379,
    'db': 0,
    'decode_responses': True
}

def get_redis_connection():
    """Returns a Redis connection object."""
    return redis.Redis(**REDIS_CONFIG)

def cache_result(key_prefix, ttl=3600):
    """Decorator to cache the result of a function in Redis."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            redis_conn = get_redis_connection()
            cache_key = f"{key_prefix}:{func.__name__}:{str(args)}:{str(kwargs)}"
            cached_result = redis_conn.get(cache_key)
            
            if cached_result is not None:
                return cached_result
            
            result = func(*args, **kwargs)
            redis_conn.setex(cache_key, ttl, result)
            return result
        return wrapper
    return decorator