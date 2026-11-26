"""Safe arithmetic model of added delay and packet loss; sends no network traffic."""
delays = [50, 150, 300]
losses = [1, 5, 10]
base_one_way_ms = 40.0
packet_count = 1000

print("Added delay  Loss  Modelled one-way delay  Expected received packets")
for delay in delays:
    for loss in losses:
        received = packet_count * (1 - loss / 100)
        print(f"{delay:>11}  {loss:>4}% {base_one_way_ms + delay:>18.1f} ms {received:>20.0f}")
print("This is a deterministic impairment illustration, not a real TCP/VoIP measurement.")
