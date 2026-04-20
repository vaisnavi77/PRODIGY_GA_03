import random
from collections import defaultdict


class MarkovChain:
    """
    A Markov Chain text generator.
    Builds a statistical model from input text and generates new text
    based on learned word transition probabilities.
    """

    def __init__(self, order=2):
        """
        order: how many previous words to consider as 'state'
               - order=1 → random, creative
               - order=2 → balanced (recommended)
               - order=3 → coherent but repetitive
        """
        self.order = order
        self.chain = defaultdict(list)
        self.start_states = []

    def train(self, text):
        """Build the Markov chain from input text."""
        words = text.split()
        if len(words) < self.order + 1:
            raise ValueError(f"Text too short. Need at least {self.order + 1} words.")

        for i in range(len(words) - self.order):
            state = tuple(words[i : i + self.order])
            next_word = words[i + self.order]
            self.chain[state].append(next_word)

            # Track sentence-starting states (for natural beginnings)
            if i == 0 or words[i - 1].endswith((".", "!", "?")):
                self.start_states.append(state)

        print(f"✅ Trained on {len(words)} words | {len(self.chain)} unique states")

    def generate(self, num_words=50, seed=None):
        """
        Generate text using the trained Markov chain.
        seed: optional starting phrase (string)
        """
        if not self.chain:
            raise RuntimeError("Model not trained. Call train() first.")

        # Choose starting state
        if seed:
            seed_words = tuple(seed.split()[-self.order :])
            current_state = seed_words if seed_words in self.chain else random.choice(list(self.chain.keys()))
        elif self.start_states:
            current_state = random.choice(self.start_states)
        else:
            current_state = random.choice(list(self.chain.keys()))

        result = list(current_state)

        for _ in range(num_words - self.order):
            if current_state not in self.chain:
                break  # Dead end — stop generation
            next_word = random.choice(self.chain[current_state])
            result.append(next_word)
            current_state = tuple(result[-self.order :])

        return " ".join(result)

    def get_stats(self):
        """Return model statistics."""
        return {
            "order": self.order,
            "unique_states": len(self.chain),
            "total_transitions": sum(len(v) for v in self.chain.values()),
            "start_states": len(self.start_states),
        }
