"""
main.py — Entry point for the Markov Chain Text Generator
Usage:
    python main.py                        # Run with built-in sample text
    python main.py --file data/sample_text.txt
    python main.py --file mytext.txt --words 80 --order 2
    python main.py --seed "artificial intelligence"
"""

import argparse
import os
from markov_chain import MarkovChain


BUILTIN_TEXT = """
The quick brown fox jumps over the lazy dog near the river bank.
The river flows gently through the green valley every morning.
Every morning the birds sing beautiful songs near the river.
Beautiful songs fill the air when birds gather near tall trees.
Tall trees provide shelter for animals during cold winter nights.
Winter nights are long and dark but stars shine brightly above.
Stars shine over mountains and valleys while the world sleeps quietly.
The world turns slowly and the seasons change with each passing month.
Each passing month brings new flowers and new life to the meadows.
Meadows full of flowers attract butterflies and bees in warm weather.
"""


def load_text(filepath):
    """Load text from a file."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def main():
    parser = argparse.ArgumentParser(description="Markov Chain Text Generator")
    parser.add_argument("--file",   type=str, help="Path to training text file")
    parser.add_argument("--words",  type=int, default=50,  help="Number of words to generate (default: 50)")
    parser.add_argument("--order",  type=int, default=2,   help="Markov chain order (default: 2)")
    parser.add_argument("--seed",   type=str, default=None, help="Seed phrase to start generation")
    parser.add_argument("--count",  type=int, default=3,   help="How many texts to generate (default: 3)")
    args = parser.parse_args()

    print("=" * 60)
    print("       MARKOV CHAIN TEXT GENERATOR")
    print("=" * 60)

    # Load training text
    if args.file:
        print(f"\n📂 Loading text from: {args.file}")
        text = load_text(args.file)
    else:
        print("\n📝 Using built-in sample text...")
        text = BUILTIN_TEXT

    # Train the model
    print(f"\n⚙️  Training model with order={args.order}...")
    model = MarkovChain(order=args.order)
    model.train(text)

    # Print stats
    stats = model.get_stats()
    print(f"\n📊 Model Stats:")
    print(f"   Order           : {stats['order']}")
    print(f"   Unique States   : {stats['unique_states']}")
    print(f"   Transitions     : {stats['total_transitions']}")
    print(f"   Start States    : {stats['start_states']}")

    # Generate text
    print(f"\n{'=' * 60}")
    print(f"  Generating {args.count} sample(s) of ~{args.words} words each")
    print(f"{'=' * 60}\n")

    for i in range(1, args.count + 1):
        generated = model.generate(num_words=args.words, seed=args.seed)
        print(f"--- Sample {i} ---")
        print(generated)
        print()

    print("✅ Done!")


if __name__ == "__main__":
    main()
