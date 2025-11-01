import os, textwrap
try:
    import openai
except Exception:
    openai = None

class AdaptiveAgent:
    def __init__(self, name, persona, logger):
        self.name = name
        self.persona = persona
        self.logger = logger
    def generate(self, topic, round_no, memory_text, knowledge, opponent_last_arg, use_openai=False):
        if use_openai and openai and os.environ.get('OPENAI_API_KEY'):
            try:
                system = f"You are {self.name}. Persona: {self.persona}\nBe concise, make one clear claim, directly rebut opponent's last point if present, and cite the knowledge points when relevant."
                user = f"Topic: {topic}\nRound: {round_no}\nKnowledge pros: {knowledge.get('pros')}\nKnowledge cons: {knowledge.get('cons')}\nMemory:\n{memory_text}\nOpponent last argument:\n{opponent_last_arg}\nRespond with a 2-4 sentence argumentative paragraph."
                resp = openai.ChatCompletion.create(
                    model='gpt-4o' if hasattr(openai,'ChatCompletion') else 'gpt-4o',
                    messages=[{'role':'system','content':system},{'role':'user','content':user}],
                    max_tokens=220,
                    temperature=0.6
                )
                text = resp['choices'][0]['message']['content'].strip()
                self.logger.log('agent_openai', {'agent': self.name, 'text': text})
                return text
            except Exception as e:
                self.logger.log('agent_openai_error', {'error': str(e)})
        base_claim = f"{self.name} argues on '{topic}' (round {round_no})"
        rebut = ''
        if opponent_last_arg:
            words = [w.strip('.,') for w in opponent_last_arg.split() if len(w)>4]
            key = words[0] if words else ''
            if key:
                rebut = f"In response to the point about '{key}', I note this counters that by referencing broader implications."
        support = ''
        if knowledge.get('pros') and self.name=='Scientist':
            support = 'Evidence: ' + '; '.join(knowledge.get('pros')[:2])
        elif knowledge.get('cons') and self.name=='Philosopher':
            support = 'Considerations: ' + '; '.join(knowledge.get('cons')[:2])
        else:
            support = 'Consider known trade-offs.'
        text = f"{base_claim}. {rebut} {support} In short, {self.name} stance stands."
        text = textwrap.fill(text, width=110)
        self.logger.log('agent_offline', {'agent': self.name, 'text': text})
        return text