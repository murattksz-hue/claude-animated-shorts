"""Turkish word timings for the cartoon short: python3 words_tr.py voice.wav words.json [model]
Writes [{"w": word, "s": start_s, "e": end_s}, ...] (the format mix.py / story.ts / Captions.tsx read).
Needs: pip install faster-whisper. Hand-fix the result afterwards: everything is timed to it."""
import json, sys
from faster_whisper import WhisperModel

src, dst = sys.argv[1], sys.argv[2]
model = WhisperModel(sys.argv[3] if len(sys.argv) > 3 else "medium", device="auto", compute_type="int8")
segs, _ = model.transcribe(src, language="tr", word_timestamps=True, vad_filter=True)
out = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for seg in segs for w in seg.words if w.word.strip()]
json.dump(out, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "words ->", dst)
