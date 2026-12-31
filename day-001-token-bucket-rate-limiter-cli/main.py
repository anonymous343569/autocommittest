"""Starter CLI entry point."""

import argparse
import json
from limiter import RateLimiterRegistry
import time

def simulate_traffic():
    registry = RateLimiterRegistry()
    client_id = "client1"
    capacity = 10
    refill_rate = 2
    bucket = registry.get_bucket(client_id, capacity, refill_rate)
    
    allowed_count = 0
    denied_count = 0
    
    for _ in range(20):
        current_time = time.time()
        if bucket.allow(current_time):
            allowed_count += 1
        else:
            denied_count += 1
    
    return {
        "allowed_count": allowed_count,
        "denied_count": denied_count
    }

def main() -> int:
    parser = argparse.ArgumentParser(description="Project CLI")
    parser.add_argument("--ping", action="store_true", help="Quick health check")
    parser.add_argument("--demo", action="store_true", help="Run demo mode")
    parser.add_argument("--simulate", action="store_true", help="Simulate traffic and output JSON summary")
    args = parser.parse_args()
    
    if args.ping:
        print("ok")
    elif args.demo:
        bucket = TokenBucket(capacity=10, refill_rate=2)
        allowed_count = 0
        denied_count = 0
        
        for _ in range(20):
            current_time = time.time()
            if bucket.allow(current_time):
                allowed_count += 1
            else:
                denied_count += 1
        
        print(f"Allowed: {allowed_count}, Denied: {denied_count}")
    elif args.simulate:
        result = simulate_traffic()
        print(json.dumps(result, indent=4))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
