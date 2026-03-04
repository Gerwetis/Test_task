import re
from collections import Counter

STOP_WORDS = {
    "the", "a", "an", "is", "are", "was", "were", "in", "on", "at",
    "to", "and", "or", "but", "of", "for", "with", "not", "it", "this", "that"
}

def analyze_text(text: str) -> dict:
    if not text or not text.strip():
        return {
            "word_count": 0,
            "char_count_with_spaces": 0,
            "char_count_without_spaces": 0,
            "sentence_count": 0,
            "top_words": []
        }

    char_count_with_spaces = len(text)
    char_count_without_spaces = len("".join(text.split()))

    text_for_sentences = text.replace("...", ".")
    sentences = [s for s in re.split(r'[.!?]+', text_for_sentences) if s.strip()]
    sentence_count = len(sentences) if sentences else (1 if text.strip() else 0)

    words = re.findall(r"[\w']+", text.lower())
    word_count = len(words)

    filtered_words = [w for w in words if w not in STOP_WORDS]
    word_counts = Counter(filtered_words)
    top_words = [{"word": word, "count": count} for word, count in word_counts.most_common(5)]

    return {
        "word_count": word_count,
        "char_count_with_spaces": char_count_with_spaces,
        "char_count_without_spaces": char_count_without_spaces,
        "sentence_count": sentence_count,
        "top_words": top_words
    }