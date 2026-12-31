class TokenBucket:
    def __init__(self, capacity: int, refill_rate: float):
        self.capacity = capacity
        self.tokens = float(capacity)
        self.refill_rate = refill_rate
        self.last_refill_time = None

    def refill(self, current_time: float):
        if self.last_refill_time is None:
            self.last_refill_time = current_time
            return
        
        time_since_last_refill = current_time - self.last_refill_time
        if time_since_last_refill > 0:
            tokens_to_add = time_since_last_refill * self.refill_rate
            self.tokens = min(float(self.capacity), self.tokens + tokens_to_add)
            self.last_refill_time = current_time

    def allow(self, current_time: float) -> bool:
        self.refill(current_time)
        if self.tokens >= 1.0:
            self.tokens -= 1.0
            return True
        return False


class RateLimiterRegistry:
    def __init__(self):
        self.buckets = {}

    def get_bucket(self, client_id: str, capacity: int, refill_rate: float):
        if client_id not in self.buckets:
            self.buckets[client_id] = TokenBucket(capacity, refill_rate)
        return self.buckets[client_id]

    def reset(self):
        self.buckets = {}
