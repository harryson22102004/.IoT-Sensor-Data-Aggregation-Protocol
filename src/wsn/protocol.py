"""Compact, versioned sensor packet encoding and integrity checks."""
import hashlib
import struct
from dataclasses import dataclass

_HEADER = struct.Struct("!BHIff")
_VERSION = 1

@dataclass(frozen=True)
class SensorPacket:
    node_id: int
    sequence: int
    temperature_c: float
    battery_pct: float

    def encode(self) -> bytes:
        if not 0 <= self.node_id <= 65535:
            raise ValueError("node_id must fit uint16")
        if not 0 <= self.sequence <= 2**32 - 1:
            raise ValueError("sequence must fit uint32")
        if not 0 <= self.battery_pct <= 100:
            raise ValueError("battery_pct must be between 0 and 100")
        body = _HEADER.pack(_VERSION, self.node_id, self.sequence,
                            self.temperature_c, self.battery_pct)
        return body + hashlib.sha256(body).digest()[:8]

    @classmethod
    def decode(cls, payload: bytes) -> "SensorPacket":
        if len(payload) != _HEADER.size + 8:
            raise ValueError("invalid packet length")
        body, tag = payload[:-8], payload[-8:]
        if hashlib.sha256(body).digest()[:8] != tag:
            raise ValueError("packet integrity check failed")
        version, node, seq, temp, battery = _HEADER.unpack(body)
        if version != _VERSION:
            raise ValueError("unsupported packet version")
        return cls(node, seq, temp, battery)
