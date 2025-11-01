import os, time
from nodes.topic_classifier import classify_topic
from nodes.knowledge_node import build_knowledge
from nodes.memory_node import MemoryNode
from nodes.validator import Validator
from nodes.logger import DebateLogger
from nodes.adaptive_agent_node import AdaptiveAgent
from nodes.judge_node import JudgeNode

def build_round_order(agentA_name, agentB_name, rounds=8):
    order = []
    for i in range(rounds):
        order.append(agentA_name if i%2==0 else agentB_name)
    return order

def main():
    logger = DebateLogger()
    use_openai = bool(os.environ.get('OPENAI_API_KEY'))
    topic = input('Enter topic for debate: ').strip()
    if not topic:
        topic = 'Should AI be regulated like medicine?'
    logger.log('topic', {'topic': topic, 'use_openai': use_openai})
    category = classify_topic(topic)
    logger.log('category', {'category': category})
    knowledge = build_knowledge(topic, category, logger, use_openai=use_openai)
    print(f"Starting debate between Scientist and Philosopher on: {topic}\n(Category: {category})\n")
    memory = MemoryNode()
    validator = Validator()
    agentA = AdaptiveAgent('Scientist', 'Evidence-focused, practical, risk-aware.', logger)
    agentB = AdaptiveAgent('Philosopher', 'Ethics-focused, autonomy and societal values.', logger)
    judge = JudgeNode(logger)
    order = build_round_order('Scientist', 'Philosopher', rounds=8)
    validator.register_rounds(order)
    for i in range(8):
        current = order[i]
        round_no = i+1
        ok, err = validator.validate_turn(current, i)
        if not ok:
            logger.log('validation_error', {'round': round_no, 'error': err})
            print(f"Validation error in round {round_no}: {err}")
            break
        mem_text = memory.get_relevant_memory_for(current, last_n=4)
        opponent_last = memory.last_opponent_argument(current)
        agent = agentA if current=='Scientist' else agentB
        reply = agent.generate(topic, round_no, mem_text, knowledge, opponent_last, use_openai=use_openai)
        ok2, err2 = validator.validate_repetition(reply)
        if not ok2:
            logger.log('repetition_error', {'round': round_no, 'agent': current, 'error': err2})
            print(f"Repetition detected in round {round_no}: {err2}")
            break
        memory.add_argument(current, reply)
        logger.log('round', {'round': round_no, 'agent': current, 'text': reply})
        print(f"[Round {round_no}] {current}: {reply}\n")
        time.sleep(0.25)
    summary, winner = judge.evaluate(memory, topic, use_openai=use_openai)
    print('\n[Judge] Summary and Decision:\n')
    print(summary)
    print(f"\n[Judge] Winner: {winner}\n")
    logger.log('final_verdict', {'winner': winner})
    print(f"Full log written to: {logger.get_path()}")
if __name__ == '__main__':
    main()