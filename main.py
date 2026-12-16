import os

ENTRY = """Bleu-inspired kitchen perfume (10 g concentrate + 40 g perfumer's alcohol)

Top: lemon oil 1.6 g, mint oil 0.4 g
Heart: grapefruit oil 1.4 g, ginger oil 0.8 g
Base: cedarwood oil 2.4 g, sandalwood oil 2.2 g, incense oil 1.2 g

1. Weigh base oils into a clean glass bottle on a 0.1 g scale; swirl.
2. Add heart oils, swirl, then top oils; cap and rest 24 hours.
3. Pour in 40 g perfumer's alcohol, cap tightly, shake gently.
4. Macerate 3-4 weeks in a dark cupboard; shake once daily the first week.
5. Chill overnight, coffee-filter into a spray bottle if cloudy.

Safety: patch-test one dab on the inner elbow and wait 24 hours before wider use; stop if it itches, and keep lemon blends off skin headed into strong sun.
"""


def validate(text):
    assert 1 <= len(text) <= 800, len(text)
    assert text.strip()
    for note in ("lemon", "grapefruit", "mint", "ginger", "cedarwood", "sandalwood", "incense"):
        assert note in text, note
    weights = [1.6, 0.4, 1.4, 0.8, 2.4, 2.2, 1.2]
    assert abs(sum(weights) - 10.0) < 1e-9  # concentrate totals exactly 10 g
    assert "patch-test" in text and "Macerate" in text


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
