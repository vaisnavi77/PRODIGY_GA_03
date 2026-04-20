"""
interactive.py — Interactive mode for exploring Markov chain generation
Run: python interactive.py
"""

from markov_chain import MarkovChain

SAMPLE_TEXTS = {
    "1": {
        "name": "Nature & Seasons",
        "text": """
        The sun rises every morning over the golden hills and valleys.
        Golden hills reflect the light of the sun in summer days.
        Summer days are long and warm with gentle breezes blowing.
        Gentle breezes carry the scent of flowers across the meadows.
        Meadows bloom with colorful flowers when spring arrives each year.
        Spring arrives after a long cold winter full of snow and ice.
        Snow and ice melt slowly in the warm rays of the rising sun.
        The rising sun warms the earth and brings life to sleeping seeds.
        """
    },
    "2": {
        "name": "Technology & Science",
        "text": """
        Computers process data at incredible speeds using powerful microchips.
        Microchips contain billions of transistors etched onto tiny silicon wafers.
        Silicon wafers are used to manufacture the processors inside modern devices.
        Modern devices connect to the internet and share data across networks.
        Networks of computers form the backbone of the global information system.
        The global information system enables people to communicate instantly worldwide.
        Scientists use computers to simulate complex systems and predict outcomes.
        Predictions based on data help engineers design safer and smarter machines.
        """
    },
    "3": {
        "name": "Ocean & Adventure",
        "text": """
        Sailors navigate the ocean using stars and ancient maps of the sea.
        The sea is deep and dark beneath the waves where creatures live.
        Creatures of the deep ocean glow with bioluminescent light in darkness.
        Darkness covers the ocean floor where sunlight never reaches below.
        Below the surface colorful fish swim through coral reefs and caves.
        Coral reefs are home to thousands of species in warm tropical waters.
        Warm tropical waters attract divers who explore the beautiful underwater world.
        The underwater world holds mysteries that scientists are still discovering today.
        """
    }
}


def run_interactive():
    print("=" * 55)
    print("   INTERACTIVE MARKOV CHAIN TEXT GENERATOR")
    print("=" * 55)

    # Choose a corpus
    print("\n📚 Choose a text corpus to train on:")
    for key, val in SAMPLE_TEXTS.items():
        print(f"   [{key}] {val['name']}")
    print("   [4] Enter your own text")

    choice = input("\nYour choice (1-4): ").strip()

    if choice in SAMPLE_TEXTS:
        training_text = SAMPLE_TEXTS[choice]["text"]
        print(f"\n✅ Using: {SAMPLE_TEXTS[choice]['name']}")
    elif choice == "4":
        print("\n✏️  Enter your text (paste multiple lines, then press Enter twice):")
        lines = []
        while True:
            line = input()
            if line == "":
                break
            lines.append(line)
        training_text = " ".join(lines)
    else:
        print("Invalid choice. Using default.")
        training_text = SAMPLE_TEXTS["1"]["text"]

    # Choose order
    print("\n⚙️  Choose chain order:")
    print("   [1] Order 1 — Creative & random")
    print("   [2] Order 2 — Balanced (recommended)")
    print("   [3] Order 3 — More coherent")
    order_input = input("\nOrder (1-3, default=2): ").strip()
    order = int(order_input) if order_input in ("1", "2", "3") else 2

    # Train
    model = MarkovChain(order=order)
    print(f"\n⚙️  Training...")
    model.train(training_text)
    stats = model.get_stats()
    print(f"   States: {stats['unique_states']} | Transitions: {stats['total_transitions']}")

    # Generate loop
    while True:
        print("\n" + "-" * 55)
        words_input = input("Words to generate (default=40, q=quit): ").strip()
        if words_input.lower() == "q":
            break
        num_words = int(words_input) if words_input.isdigit() else 40

        seed = input("Seed phrase (or press Enter to skip): ").strip() or None

        result = model.generate(num_words=num_words, seed=seed)
        print(f"\n📝 Generated Text:\n")
        print(result)

    print("\n👋 Goodbye!")


if __name__ == "__main__":
    run_interactive()
