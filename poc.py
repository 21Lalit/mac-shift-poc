"""Evaluate a MAC-only allowlist against three synthetic device records."""

REGISTERED_MAC = "02:00:00:00:00:01"
ALLOWED_MACS = {REGISTERED_MAC}


def main():
    observations = [
        ("Registered laptop", REGISTERED_MAC),
        ("Guest laptop", "02:00:00:00:00:02"),
        ("Guest laptop", REGISTERED_MAC),
    ]
    for device, reported_mac in observations:
        decision = "ALLOW" if reported_mac in ALLOWED_MACS else "DENY"
        print(f"{device} | {reported_mac} | {decision}")


if __name__ == "__main__":
    main()
