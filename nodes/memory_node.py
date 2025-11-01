from collections import defaultdict
class MemoryNode:
    def __init__(self):
        self.transcript = []
        self.agent_points = defaultdict(list)
    def add_argument(self, agent_name, text):
        item = {'agent': agent_name, 'text': text}
        self.transcript.append(item)
        self.agent_points[agent_name].append(text)
    def get_relevant_memory_for(self, agent_name, last_n=4):
        # return last_n items from the other agent only
        other = [t for t in self.transcript if t['agent'] != agent_name]
        return '\n'.join([f"[{i+1}] {t['agent']}: {t['text']}" for i,t in enumerate(other[-last_n:])])
    def full_summary(self):
        bullets = []
        for i,t in enumerate(self.transcript):
            bullets.append(f"{i+1}. ({t['agent']}) {t['text']}")
        return '\n'.join(bullets)
    def last_opponent_argument(self, agent_name):
        # return the last argument by opponent or empty
        for t in reversed(self.transcript):
            if t['agent'] != agent_name:
                return t['text']
        return ''