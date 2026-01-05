"""
Redis Cache Utilities
=====================

Simple Redis caching utilities for performance optimization.

Key concepts:
- Caching expensive database queries
- TTL (Time To Live) for cache expiration
- Cache invalidation strategies
"""

import json
from typing import Any

import redis.asyncio as redis

from app.config import settings

# Create Redis client
redis_client = redis.from_url(str(settings.REDIS_URL), decode_responses=True)


async def cache_get(key: str) -> Any | None:
    """
    Get a value from cache.

    Args:
        key: Cache key

    Returns:
        Cached value or None if not found

    Example:
        user_data = await cache_get(f"user:{user_id}")
        if user_data is None:
            # Cache miss - fetch from database
            user_data = await fetch_from_db(user_id)
            await cache_set(f"user:{user_id}", user_data)
    """
    value = await redis_client.get(key)
    if value is None:
        return None

    try:
        # Try to deserialize JSON
        return json.loads(value)
    except json.JSONDecodeError:
        # Return as string if not JSON
        return value


async def cache_set(
    key: str,
    value: Any,
    ttl: int | None = None,
) -> None:
    """
    Set a value in cache.

    Args:
        key: Cache key
        value: Value to cache (will be JSON serialized)
        ttl: Time to live in seconds (default from settings)

    Example:
        await cache_set(f"user:{user_id}", user_data, ttl=300)
    """
    if ttl is None:
        ttl = settings.CACHE_TTL

    # Serialize to JSON if not a string
    if not isinstance(value, str):
        value = json.dumps(value)

    await redis_client.setex(key, ttl, value)


async def cache_delete(key: str) -> None:
    """
    Delete a value from cache.

    Args:
        key: Cache key

    Example:
        # Invalidate cache when user is updated
        await cache_delete(f"user:{user_id}")
    """
    await redis_client.delete(key)


async def cache_delete_pattern(pattern: str) -> None:
    """
    Delete all keys matching a pattern.

    Args:
        pattern: Redis key pattern (e.g., "user:*")

    Example:
        # Invalidate all user caches
        await cache_delete_pattern("user:*")
    """
    keys = []
    async for key in redis_client.scan_iter(match=pattern):
        keys.append(key)

    if keys:
        await redis_client.delete(*keys)


async def close_cache() -> None:
    """Close Redis connection."""
    await redis_client.close()
