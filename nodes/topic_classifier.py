# Simple topic classifier based on keywords. Expands categories as needed.
def classify_topic(topic):
    t = topic.lower()
    categories = []
    if any(k in t for k in ['ai','artificial intelligence','machine learning','algorithm','model']):
        categories.append('Technology')
    if any(k in t for k in ['ethic','ethics','moral','philosophy','autonomy','freedom']):
        categories.append('Philosophy')
    if any(k in t for k in ['health','medicine','clinical','doctor','patient','regulat']):
        categories.append('Medicine')
    if any(k in t for k in ['policy','government','law','regulation','politic']):
        categories.append('Politics')
    if any(k in t for k in ['environment','climate','sustain']):
        categories.append('Environment')
    if not categories:
        categories.append('General')
    return categories[0]  # primary category