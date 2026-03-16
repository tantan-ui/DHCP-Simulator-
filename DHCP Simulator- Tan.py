import random
from datetime import datetime, timedelta
import time
import sys

def ip_pool(size=6, min_val=1, max_val=20):
    pool = set()
    while len(pool) < size:
        pool.add(random.randint(min_val, max_val))
    print(f"Your current IP Pool: {sorted(pool)}")
    return pool

def lease(minutes=5):
    return datetime.now() + timedelta(minutes=minutes)

def cleanup_expired(assignments, pool):
    now = datetime.now()
    expired = []

    for name, (value, expiry) in assignments.items():
        if now >= expiry:
            expired.append(name)

    for name in expired:
        value, _ = assignments.pop(name)
        pool.add(value)
        print(f"\n[LEASE EXPIRED] {name}'s lease ended.")
        print(f"[SYSTEM] Sending shutdown signal to {name}...")
        print(f"[SYSTEM] {name} is now disconnected.\n")
        sys.exit()

def dhcp():
    pool = ip_pool()
    assignments = {}

    print("\nEnter a name to get a value.")
    print("Commands: show, exit\n")

    while True:
        cleanup_expired(assignments, pool)

        if assignments:
            time.sleep(1)  # small delay so loop is not too fast

        name = input("> ").strip()

        if name.lower() == "exit":
            break

        if name.lower() == "show":
            print(f"\nPool left ({len(pool)}): {sorted(pool)}")
            if not assignments:
                print("Assignments: (none)\n")
            else:
                print("Assignments:")
                for n, (val, exp) in assignments.items():
                    print(f"  {n} -> {val} (expires: {exp.strftime('%H:%M:%S')})")
                print()
            continue

        if not name:
            print("Name can't be empty.")
            continue

        if name in assignments:

            value, expiry = assignments[name]

            a = input("Do you want to extend your lease? (yes/no): ").strip().lower()

            if a == "yes":
                base = max(expiry, datetime.now())
                new_expiry = base + timedelta(minutes=5)
                assignments[name] = (value, new_expiry)
                print(f"Lease extended until {new_expiry.strftime('%H:%M:%S')}")

            else:
                print("Lease not extended.")
                print(f"Shutting down")
                sys.exit()

            continue


        if not pool:
            print("No values left in the pool!")
            continue

        value = pool.pop()
        expiry = lease(minutes=1)
        assignments[name] = (value, expiry)

        print(f"Assigned {value} to '{name}' (lease until {expiry.strftime('%H:%M:%S')})")

if __name__ == "__main__":
    dhcp()

