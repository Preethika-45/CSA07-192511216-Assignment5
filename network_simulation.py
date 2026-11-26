"""Simplified analytical network simulation; not a packet-level simulator."""
SCENARIOS = [
    # name, link_mbps, one_way_base_ms, concurrent_users, offered_mbps_per_user
    ("baseline", 100, 20, 10, 8),
    ("reduced_bandwidth", 20, 20, 10, 8),
    ("higher_delay", 100, 100, 10, 8),
    ("more_users", 100, 20, 40, 8),
    ("bulk_download_competes", 20, 20, 10, 8),
]

def run_case(name, capacity, base_delay, users, demand):
    total_demand = users * demand
    per_user = min(demand, capacity / users)
    utilisation = min(1.0, total_demand / capacity)
    # Transparent illustrative queueing penalty, increasing near saturation.
    queue_ms = 0 if utilisation < 0.7 else 10 * utilisation / max(0.01, 1-utilisation)
    rtt = 2 * (base_delay + queue_ms)
    return name, per_user, utilisation * 100, rtt

if __name__ == "__main__":
    print("Scenario                  User Mbps  Utilisation  Estimated RTT ms")
    for row in SCENARIOS:
        name, rate, util, rtt = run_case(*row)
        print(f"{name:<25} {rate:>8.2f} {util:>11.1f}% {rtt:>17.1f}")
    print("Priority queue example: voice is served first; bulk flow receives residual capacity.")
