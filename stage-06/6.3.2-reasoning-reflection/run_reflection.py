import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))   # agents_common.py inga irukku
from agents_common import ask  # noqa: E402

# python run_reflection.py "The AC in room 305 made noise all night and nobody came when I called."
complaint = sys.argv[1] if len(sys.argv) > 1 else "The AC in room 305 made noise all night and nobody came when I called."
RULES = "polite; says sorry once; offers exactly one clear action; under 60 words; no promise of a free stay"

# step 1: first draft
draft = ask(f"Write a hotel reply to this guest complaint:\n{complaint}")
print("Draft:", draft, "\n")

# step 2: model thannoda draft-a thaane check pannum (reflection). Max 2 round.
for round_no in range(1, 3):
    review = ask(
        f"Check this reply against these rules: {RULES}.\n"
        "Answer exactly 'OK' if every rule passes, otherwise list the broken rules in one line.\n"
        f"Reply: {draft}"
    )
    print(f"Review {round_no}: {review}")
    if review.strip().upper().startswith("OK"):
        break                                              # ellaa rule-um pass -> mudichu
    # step 3: kandupidicha thappa fix panni rewrite
    draft = ask(f"Rewrite the reply and fix these problems: {review}\nOriginal reply: {draft}")
    print(f"Revised {round_no}:", draft, "\n")

print("\nFinal reply:", draft)
