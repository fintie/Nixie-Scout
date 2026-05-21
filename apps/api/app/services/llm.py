from typing import Any


class LLMService:
    def embed_text(self, text: str) -> list[float]:
        seed = sum(ord(char) for char in text[:128]) % 1000
        return [round((seed + index) / 1000, 4) for index in range(12)]

    def enrich_event(self, title: str, description: str) -> dict[str, Any]:
        text = f'{title} {description}'.lower()
        categories = []
        for keyword, category in {
            'ai': 'AI',
            'startup': 'Startup',
            'founder': 'Startup',
            'web3': 'Web3',
            'security': 'Cybersecurity',
            'music': 'Music',
            'food': 'Food',
            'family': 'Family',
            'stem': 'Education',
            'investor': 'Investor',
            'cloud': 'Cloud',
            'data': 'Data',
        }.items():
            if keyword in text and category not in categories:
                categories.append(category)

        return {
            'categories': categories or ['General'],
            'audience': ['Professionals'] if any(word in text for word in ['founder', 'investor', 'developer']) else ['General public'],
            'industry': categories[0] if categories else 'General',
            'event_intent': 'networking' if 'network' in text or 'meetup' in text else 'learning',
            'networking_value': 'high' if 'meetup' in text or 'founder' in text else 'medium',
            'technical_level': 'advanced' if 'security' in text or 'data' in text else 'mixed',
            'family_friendly': 'family' in text,
            'free_paid_flag': 'free' if 'free' in text else 'paid',
            'recommended_personas': ['founders', 'operators', 'builders'] if 'startup' in text or 'founder' in text else ['locals'],
        }
