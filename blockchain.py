import hashlib
import json
from datetime import datetime, timezone

class Blockchain:
    """A small educational blockchain. Not suitable for real financial use."""
    def __init__(self):
        self.chain = []
        self.add_block({"type": "genesis", "message": "Genesis block"})

    def _hash(self, block):
        encoded = json.dumps(block, sort_keys=True, separators=(",", ":")).encode()
        return hashlib.sha256(encoded).hexdigest()

    def add_block(self, transaction):
        previous_hash = self.chain[-1]["hash"] if self.chain else "0" * 64
        block = {
            "index": len(self.chain),
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "transaction": transaction,
            "previous_hash": previous_hash
        }
        block["hash"] = self._hash(block)
        self.chain.append(block)
        return block

    def is_valid(self):
        for i, block in enumerate(self.chain):
            stored_hash = block["hash"]
            unhashed = {k: v for k, v in block.items() if k != "hash"}
            if self._hash(unhashed) != stored_hash:
                return False
            expected_previous = self.chain[i-1]["hash"] if i else "0" * 64
            if block["previous_hash"] != expected_previous:
                return False
        return True
