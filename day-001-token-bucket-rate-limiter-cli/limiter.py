class TokenBucket:
    def __init__(self, capacity: int, refill_rate: float):
        self.capacity = capacity
        self.tokens = capacity
        self.refill_rate = refill_rate
        self.last_refill_time = 0

    def refill(self, current_time: float):
        time_since_last_refill = current_time - self.last_refill_time
        tokens_to_add = time_since_last_refill * self.refill_rate
        self.tokens = min(self.capacity, self.tokens + tokens_to_add)
        self.last_refill_time = current_time

    def allow(self, current_time: float) -> bool:
        self.refill(current_time)
        if self.tokens >= 1:
            self.tokens -= 1
            return True
        return False
