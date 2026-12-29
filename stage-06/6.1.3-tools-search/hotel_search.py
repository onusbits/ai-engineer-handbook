"""Search tool: hotel knowledge base keyword search (practice version).

Real project-la idhu stage 05 vector search ILLA web search API aagum.
"""
KNOWLEDGE = [
    {"title": "Breakfast", "text": "Breakfast is served from 7:00 to 10:00 AM in the Garden Cafe. Price is 450 INR per person."},
    {"title": "Check-out", "text": "Check-out time is 11:00 AM. Late check-out until 2:00 PM costs 50 percent of one night."},
    {"title": "Pets", "text": "Pets are not allowed in rooms. Guide dogs are welcome."},
    {"title": "Pool", "text": "The rooftop pool is open from 6:00 AM to 9:00 PM. Towels are provided."},
    {"title": "Airport shuttle", "text": "Airport shuttle costs 800 INR one way. Book at least 24 hours before."},
    {"title": "Parking", "text": "Free parking for hotel guests. Valet service is available on request."},
]
STOP = {"the", "and", "can", "what", "when", "how", "for", "you", "your", "with", "are", "is", "a", "i", "my", "do", "does"}


def search_hotel_info(query, limit=2):
    # query-la irukka words, entry-la evlo irukku nu count pannum (simple keyword score)
    words = [w for w in query.lower().replace("?", " ").split() if w not in STOP]
    scored = []
    for entry in KNOWLEDGE:
        text = f"{entry['title']} {entry['text']}".lower()
        score = sum(word in text for word in words)
        if score:
            scored.append((score, entry))
    scored.sort(key=lambda pair: pair[0], reverse=True)
    results = [entry for _, entry in scored[:limit]]
    return {"results": results} if results else {"results": [], "note": "no match found"}


DECLARATIONS = [{
    "type": "function",
    "name": "search_hotel_info",
    "description": "Search hotel information such as breakfast, check-out, pets, pool, shuttle and parking. Use short keywords.",
    "parameters": {
        "type": "object",
        "properties": {"query": {"type": "string", "description": "Short keywords, for example: breakfast time"}},
        "required": ["query"],
    },
}]

FUNCTIONS = {"search_hotel_info": search_hotel_info}
