"""Deterministic cluster-based WSN simulation."""
from dataclasses import dataclass
from .protocol import SensorPacket

@dataclass
class Node:
    node_id: int
    battery_pct: float = 100.0

def run_simulation(node_count: int = 10, rounds: int = 5, seed: int = 7):
    if node_count < 2 or rounds < 1:
        raise ValueError("need at least two nodes and one round")
    nodes = [Node(i) for i in range(node_count)]
    cluster_head = nodes[0]
    transmissions = []
    for seq in range(rounds):
        readings = []
        for node in nodes[1:]:
            temperature = 22.0 + ((node.node_id * 13 + seq * 7 + seed) % 90) / 10
            node.battery_pct = max(0.0, node.battery_pct - 0.15)
            packet = SensorPacket(node.node_id, seq, temperature, node.battery_pct)
            readings.append(SensorPacket.decode(packet.encode()))
        cluster_head.battery_pct = max(0.0, cluster_head.battery_pct - 0.4)
        transmissions.append({"round": seq, "aggregated_nodes": len(readings),
                              "mean_temperature_c": sum(x.temperature_c for x in readings) / len(readings),
                              "cluster_head_battery_pct": cluster_head.battery_pct})
    return transmissions

if __name__ == "__main__":
    for record in run_simulation():
        print(record)
