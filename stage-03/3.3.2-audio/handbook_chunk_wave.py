# Saved from the old handbook lesson (kept here so nothing is lost).
import wave

def chunks(path, size_s=60, overlap_s=2):
    with wave.open(path, "rb") as w:
        rate, total = w.getframerate(), w.getnframes()
        start = 0
        while start < total:
            w.setpos(start)
            data = w.readframes(size_s * rate)
            end = start + len(data) // (w.getsampwidth() * w.getnchannels())
            yield start / rate, end / rate, data
            if end >= total:
                break
            start = end - overlap_s * rate
