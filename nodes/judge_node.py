import os
try:
    import openai
except Exception:
    openai = None

class JudgeNode:
    def __init__(self, logger):
        self.logger = logger
    def evaluate(self, memory_node, topic, use_openai=False):
        transcript = memory_node.transcript
        if use_openai and openai and os.environ.get('OPENAI_API_KEY'):
            try:
                system = "You are an impartial judge. Provide a concise summary, evaluate each side's strengths and weaknesses, and pick a winner with justification."
                content = "Topic: {}\nTranscript:\n{}".format(topic, '\n'.join([f"({t['agent']}) {t['text']}" for t in transcript]))
                resp = openai.ChatCompletion.create(
                    model='gpt-4o' if hasattr(openai,'ChatCompletion') else 'gpt-4o',
                    messages=[{'role':'system','content':system},{'role':'user','content':content}],
                    max_tokens=400,
                    temperature=0.2
                )
                text = resp['choices'][0]['message']['content'].strip()
                winner = 'Undecided'
                if 'Winner' in text:
                    winner = text.split('Winner')[-1].strip().split('\n')[0]
                self.logger.log('judge_openai', {'result': text})
                return text, winner
            except Exception as e:
                self.logger.log('judge_openai_error', {'error': str(e)})
        scores = {}
        kws = {
            'Scientist': ['evidence','risk','safety','clinical','data','study','trial'],
            'Philosopher': ['autonomy','freedom','ethic','ethics','value','progress','moral']
        }
        for t in transcript:
            agent = t['agent']
            scores.setdefault(agent,0)
            txt = t['text'].lower()
            for kw in kws.get(agent,[]):
                if kw in txt:
                    scores[agent]+=1
            if 'response' in txt or 'in response' in txt or 'however' in txt:
                scores[agent]+=0.5
        for t in transcript:
            agent = t['agent']
            scores.setdefault(agent,0)
            scores[agent]+= len(t['text'].split())/60.0
        sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        winner = sorted_scores[0][0] if sorted_scores else 'Scientist'
        summary_lines = []
        summary_lines.append('Summary of points:')
        for i,t in enumerate(transcript):
            summary_lines.append(f"{i+1}. ({t['agent']}) {t['text']}")
        reason = f"Scores: {scores}. Heuristic judge chosen winner: {winner}."
        full = '\n'.join(summary_lines) + '\n\n' + reason
        self.logger.log('judge_offline', {'scores': scores, 'winner': winner})
        return full, winner