"""Starter CLI entry point."""

import argparse
from limiter import TokenBucket
import time

def main() -> int:
    parser = argparse.ArgumentParser(description="Project CLI")
    parser.add_argument("--ping", action="store_true", help="Quick health check")
    parser.add_argument("--demo", action="store_true", help="Run demo mode")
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
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
