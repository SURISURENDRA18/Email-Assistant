import re
from difflib import SequenceMatcher

def fact_recall_score(facts, email):
    email = email.lower()

    sentences = re.split(r'[.!?]+', email)
    sentences = [s.strip() for s in sentences if s.strip()]

    def similarity(a, b):
        return SequenceMatcher(None, a, b).ratio()

    matched = 0

    for fact in facts:
        fact = fact.lower()
        words = fact.split()

        
        if all(word in email for word in words):
            matched += 1
            continue

        
        if any(similarity(fact, sentence) > 0.5 for sentence in sentences):
            matched += 1

    return matched / len(facts) if facts else 0



def tone_score(email, expected_tone):
    email = email.lower()

    tone_keywords = {
        "professional": ["regards", "thank you", "appreciate"],
        "formal": ["dear", "sincerely", "kindly"],
        "polite": ["please", "thank you", "would appreciate"],
        "urgent": ["urgent", "as soon as possible", "immediately"],
        "empathetic": ["appreciate", "understand", "grateful"]
    }

    keywords = tone_keywords.get(expected_tone.lower(), [])

    if not keywords:
        return 0.5

    matches = sum(1 for k in keywords if k in email)
    keyword_score = matches / len(keywords)

    
    has_greeting = "dear" in email
    has_closing = "regards" in email or "sincerely" in email

    structure_bonus = 0.2 if (has_greeting and has_closing) else 0

    return min(1.0, keyword_score + structure_bonus)



def conciseness_score(email):
    words = len(email.split())

    ideal_min, ideal_max = 80, 150
    ideal_mid = (ideal_min + ideal_max) / 2

    if ideal_min <= words <= ideal_max:
        return 1.0

    deviation = abs(words - ideal_mid)

    return max(0, 1 - deviation / 150)



def similarity_score(reference, generated):
    return SequenceMatcher(None, reference.lower(), generated.lower()).ratio()