# Saved from the old handbook lesson (kept here so nothing is lost).
import wave

# 1. test-ku 125 second silent audio file create pannudhu
with wave.open("call.wav", "wb") as w:
    w.setnchannels(1)       # mono
    w.setsampwidth(2)       # 16-bit
    w.setframerate(16000)   # 16 kHz
    w.writeframes(b"\x00\x00" * 16000 * 125)

# 2. 60 second thundugalaa pirikkudhu, 2 second overlap
with wave.open("call.wav", "rb") as w:
    rate, total = w.getframerate(), w.getnframes()
    start, number = 0, 1
    while start < total:
        w.setpos(start)
        data = w.readframes(60 * rate)
        end = min(start + 60 * rate, total)
        with wave.open(f"part{number}.wav", "wb") as out:
            out.setparams(w.getparams())
            out.writeframes(data)
        print(f"part{number}.wav : {start // rate}s to {end // rate}s")
        if end == total:
            break
        start, number = end - 2 * rate, number + 1
