# Saved from the old handbook lesson (kept here so nothing is lost).
import re

CHUNK_WORDS = 12  # demo-ku chinna alavu (real app-la tokens kanakku)

# 1. periya document (demo-ku chinnadhu)
DOCUMENT = """Leave policy. Employees get 18 days of leave each year.
Travel policy. Flights need manager approval before booking.
Room policy. A meeting room can be booked for two hours.
Laptop policy. Report a lost laptop within one day.
Security policy. Visitors need approval at the front desk."""

def split(text):
    # sentence-a udaikkaama, chinna thundugalaa serkkudhu
    chunks, current, count = [], [], 0
    for line in text.splitlines():
        size = len(line.split())
        if current and count + size > CHUNK_WORDS:
            chunks.append(" ".join(current))
            current, count = [], 0
        current.append(line)
        count += size
    return chunks + [" ".join(current)] if current else chunks

def map_step(chunk, keyword):
    # ovvoru chunk-layum thaniya thedudhu (real app-la oru model call)
    sentences = re.split(r"(?<=\.)\s+", chunk)
    return [s for s in sentences if keyword in s.lower()]

def reduce_step(results):
    # kidaicha badhilgala onnaa serkkudhu, chunk number-oda
    return [f"[chunk {n}] {s}" for n, found in results for s in found]

chunks = split(DOCUMENT)
results = [(n, map_step(c, "approval")) for n, c in enumerate(chunks, 1)]
print("Chunks:", len(chunks))
for line in reduce_step(results):
    print(line)
