import time
from limiter import RateLimiterRegistry, TokenBucket

def test_token_bucket():
    # If capacity is 2 and we consume 3 tokens instantaneously without time passing, 
    # the 3rd check should fail.
    t = time.time()
    bucket = TokenBucket(capacity=2, refill_rate=2)
    assert bucket.allow(t) is True
    assert bucket.allow(t) is True
    assert bucket.allow(t) is False

def test_rate_limiter_registry():
    registry = RateLimiterRegistry()
    t = time.time()
    bucket1 = registry.get_bucket("client1", capacity=2, refill_rate=2)
    bucket2 = registry.get_bucket("client2", capacity=2, refill_rate=2)
    assert bucket1 is not bucket2
    assert bucket1.allow(t) is True
    assert bucket2.allow(t) is True

def test_reset():
    registry = RateLimiterRegistry()
    t = time.time()
    bucket = registry.get_bucket("client1", capacity=1, refill_rate=2)
    assert bucket.allow(t) is True
    assert bucket.allow(t) is False
    registry.reset()
    new_bucket = registry.get_bucket("client1", capacity=1, refill_rate=2)
    assert new_bucket.allow(t) is True
