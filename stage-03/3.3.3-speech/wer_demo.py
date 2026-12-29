# Saved from the old handbook lesson (kept here so nothing is lost).
def wer(correct, predicted):
    r, h = correct.lower().split(), predicted.lower().split()
    prev = list(range(len(h) + 1))
    for i, rw in enumerate(r, 1):
        cur = [i]
        for j, hw in enumerate(h, 1):
            cur.append(min(prev[j] + 1,                # word missing
                           cur[j - 1] + 1,             # extra word
                           prev[j - 1] + (rw != hw)))  # wrong word
        prev = cur
    return prev[-1] / len(r)

correct = "please book a room for five people tomorrow"
predicted = "please book the room for nine people tomorrow"
print(f"WER = {wer(correct, predicted):.0%}")
