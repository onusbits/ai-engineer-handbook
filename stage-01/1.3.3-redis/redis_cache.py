# Topic: 1.3.3 Redis
# Setup once: uv add redis  and start Redis:  docker run -d --name lab-redis -p 6379:6379 redis:7
# Run: uv run stage-01/1.3.3-redis/redis_cache.py
# Use case 1: cache a slow answer. Use case 2: allow only 3 requests per minute (rate limit).
import time

import redis

r = redis.Redis(host="localhost", port=6379, decode_responses=True)  # text, not bytes


def slow_answer(question: str) -> str:
    """Pretend this is an LLM call that takes time and costs money."""
    time.sleep(1)
    return f"answer for '{question}'"


def cached_answer(question: str) -> str:
    key = f"answer:{question}"
    cached = r.get(key)
    if cached is not None:
        return f"{cached} (from cache)"
    answer = slow_answer(question)
    r.set(key, answer, ex=60)  # keep for 60 seconds, then Redis deletes it
    return f"{answer} (new)"


def allowed(user: str, limit: int = 3) -> bool:
    key = f"hits:{user}"
    count = r.incr(key)  # +1, and creates the key if missing
    if count == 1:
        r.expire(key, 60)  # counting window = 60 seconds
    return count <= limit


def main() -> None:
    r.flushdb()  # clean start (only for practice)
    print(cached_answer("what is redis"))
    print(cached_answer("what is redis"))
    print("TTL left:", r.ttl("answer:what is redis"), "sec")
    for i in range(1, 5):
        print(f"request {i} allowed?", allowed("ravi"))


if __name__ == "__main__":
    main()
