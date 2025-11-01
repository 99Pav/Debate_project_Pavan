import os
try:
    import openai
except Exception:
    openai = None

def build_knowledge(topic, category, logger, use_openai=False):
    # Returns a dict with 'pros' and 'cons' lists and 'context' string
    if use_openai and openai and os.environ.get('OPENAI_API_KEY'):
        try:
            prompt = f"Provide a concise list of key pros and cons and a short context paragraph for the topic: {topic}. Output JSON with keys: pros, cons, context."
            resp = openai.ChatCompletion.create(
                model='gpt-4o' if hasattr(openai,'ChatCompletion') else 'gpt-4o',
                messages=[{'role':'user','content':prompt}],
                max_tokens=300,
                temperature=0.3
            )
            txt = resp['choices'][0]['message']['content']
            import json
            data = {}
            try:
                data = json.loads(txt)
            except Exception:
                data = {'pros':[], 'cons':[], 'context': txt}
            logger.log('knowledge_openai', {'topic': topic, 'category': category, 'raw': txt})
            return data
        except Exception as e:
            logger.log('knowledge_openai_error', {'error': str(e)})
    # Offline heuristic knowledge builder
    pros = []
    cons = []
    context = f"Context: {topic} (category: {category})"
    if category == 'Technology':
        pros = ['Accelerates innovation','Increases efficiency','Solves complex tasks']
        cons = ['Risk of misuse','Bias and fairness issues','Unemployment concerns']
    elif category == 'Medicine':
        pros = ['Improves diagnostics','Standardizes care','Enables personalized medicine']
        cons = ['Regulatory burden','Cost of trials','Potential for clinical errors']
    elif category == 'Philosophy':
        pros = ['Encourages critical thought','Protects autonomy']
        cons = ['May hinder rapid change','Ambiguity in moral frameworks']
    else:
        pros = ['Potential benefits exist','Can enable progress']
        cons = ['Unknown risks','Requires governance']
    logger.log('knowledge_offline', {'topic': topic, 'category': category, 'pros': pros, 'cons': cons})
    return {'pros': pros, 'cons': cons, 'context': context}