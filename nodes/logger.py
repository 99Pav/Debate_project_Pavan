import datetime, json, os
LOG_PATH = os.path.join(os.path.dirname(__file__), '..', 'debate_log.txt')

class DebateLogger:
    def __init__(self):
        self.path = os.path.abspath(LOG_PATH)
        with open(self.path, 'w', encoding='utf-8') as f:
            f.write(f"Advanced Debate Log started at {datetime.datetime.now().isoformat()}\n\n")
    def log(self, tag, payload):
        ts = datetime.datetime.now().isoformat()
        entry = {'time': ts, 'tag': tag, 'payload': payload}
        with open(self.path, 'a', encoding='utf-8') as f:
            f.write(json.dumps(entry, ensure_ascii=False) + '\n')
    def get_path(self):
        return self.path