import os

ENTRY = """La Vie, Kitchen-Style (inspired-by, 10g)
Use skin-safe fragrance oils/accords, not food flavouring; weigh on a 0.01g scale:
Top: pear 0.30g, blackcurrant 0.20g
Heart: iris 0.30g, jasmine 0.25g, orange blossom 0.20g
Base: praline 0.30g, vanilla 0.20g, tonka bean 0.15g, patchouli 0.10g
Perfumer's alcohol 8.00g. Total 10.00g (20% scent).
1. In a clean glass add base, heart, then top; swirl 30 seconds.
2. Stir in alcohol slowly for 1 minute; funnel into a dark 15ml spray bottle, cap, label date.
3. Macerate cool/dark 14 days, shake gently daily in week 1, then leave still; rest 24h and test on paper. Pear-blackcurrant sparkles, iris-jasmine turns powdery, praline-vanilla-tonka dries warm over patchouli.
Patch test: dab inside your elbow, wait 24 hours; do not wear if irritation occurs.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
