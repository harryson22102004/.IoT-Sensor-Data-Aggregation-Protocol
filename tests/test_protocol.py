import unittest
from wsn.protocol import SensorPacket
from wsn.simulation import run_simulation

class ProtocolTests(unittest.TestCase):
    def test_round_trip(self):
        p = SensorPacket(12, 3, 24.5, 87.0)
        self.assertEqual(SensorPacket.decode(p.encode()), p)

    def test_corruption_detected(self):
        data = bytearray(SensorPacket(1, 0, 20.0, 90.0).encode())
        data[2] ^= 1
        with self.assertRaisesRegex(ValueError, "integrity"):
            SensorPacket.decode(bytes(data))

    def test_simulation_rounds(self):
        result = run_simulation(10, 5)
        self.assertEqual(len(result), 5)
        self.assertEqual(result[0]["aggregated_nodes"], 9)

if __name__ == "__main__":
    unittest.main()
