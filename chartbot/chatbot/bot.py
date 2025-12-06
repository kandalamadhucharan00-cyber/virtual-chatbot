import re
import difflib


class SimpleChatBot:

    def __init__(self):
        # Keep a small list of intents and friendly replies. Patterns are
        # regular expressions to catch common phrasings.
        self.responses = [
            (r"hi|hello|hey", "Hello! How can I help you today?"),
            (r"what is your name", "I'm your virtual assistant chatbot."),
            (r"how are you", "I'm doing great! How can I assist you today?"),
            (r"i need support|help|support", "Sure — please describe the issue you need help with."),
            (r"quit|bye|goodbye", "Goodbye! If you need anything else, just ask."),
            (r"price|pricing|cost", "For pricing details, please tell me which product or service you mean."),
            (r"contact|email|phone", "You can reach support at support@example.com."),
            (r"hours|open|close|availability", "Our support is available 9am–5pm Monday to Friday."),
        ]

    def _readable_from_pattern(self, pattern: str) -> str:
        # Convert a regex-ish pattern into a readable phrase for fuzzy matching.
        text = re.sub(r"[\\\^\$\*\+\?\(\)\[\]\{\}]", "", pattern)
        text = text.replace('|', ' ')
        return text.strip()

    def get_response(self, message: str) -> str:
        message_clean = message.lower().strip()

        # First try exact regex matches for high-confidence replies.
        for pattern, response in self.responses:
            try:
                if re.search(pattern, message_clean):
                    return response
            except re.error:
                continue

        # Fallback: choose the most related response using fuzzy similarity
        # on readable forms of the patterns. This ensures the bot always
        # returns a related answer instead of "not sure".
        candidates = [(self._readable_from_pattern(pat), resp) for pat, resp in self.responses]

        best_resp = None
        best_score = -1.0
        for readable, resp in candidates:
            if not readable:
                continue
            score = difflib.SequenceMatcher(None, message_clean, readable).ratio()
            if score > best_score:
                best_score = score
                best_resp = resp

        # If fuzzy score is extremely low, try a simple keyword overlap heuristic
        if (best_score is None) or (best_score < 0.2):
            words = set(re.findall(r"\w+", message_clean))
            best2 = None
            best2_count = 0
            for readable, resp in candidates:
                common = words & set(re.findall(r"\w+", readable))
                if len(common) > best2_count:
                    best2_count = len(common)
                    best2 = resp
            if best2:
                return best2

        # Final fallback: return the best fuzzy match (may be low confidence,
        # but it's related to user's input per your request).
        return best_resp or "I'm here to help — tell me more about what you need." 
