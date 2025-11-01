class Validator:
    def __init__(self):
        self.seen_hashes = set()
        self.expected_order = []
    def register_rounds(self, order):
        self.expected_order = order.copy()
    def validate_turn(self, agent_name, round_index):
        expected = self.expected_order[round_index]
        if agent_name != expected:
            return False, f"Turn violation: expected {expected}, got {agent_name}"
        return True, None
    def validate_repetition(self, text):
        h = text.strip().lower()
        if h in self.seen_hashes:
            return False, "Repeated or duplicate argument detected"
        self.seen_hashes.add(h)
        return True, None