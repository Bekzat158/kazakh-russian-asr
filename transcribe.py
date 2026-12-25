"""Turn mixed Kazakh-Russian speech into text.

python transcribe.py recording.mp3                 text with timestamps
python transcribe.py recording.mp3 --srt out.srt   also save subtitles
python transcribe.py recording.mp3 --words-only    lower case, no punctuation, slightly more accurate
"""
import argparse

import torch
from transformers import AutoModel


def clock(seconds):
    ms = round(seconds * 1000)
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def main():
    p = argparse.ArgumentParser(description="Mixed Kazakh-Russian speech to text")
    p.add_argument("audio", help="any file that ffmpeg can read")
    p.add_argument("--srt", help="save subtitles to this file")
    p.add_argument("--words-only", action="store_true", help="lower case, no punctuation")
    p.add_argument("--language", default="kk-ru", choices=["kk-ru", "kk", "ru"])
    p.add_argument("--model", default="titan158/kazakh-russian-asr-gigaam")
    a = p.parse_args()

    gpu = torch.cuda.is_available()
    model = AutoModel.from_pretrained(
        a.model, trust_remote_code=True, device="cuda" if gpu else "cpu", fp16_encoder=gpu
    ).eval()
    result = model.transcribe_longform(a.audio, language=a.language)["raw" if a.words_only else "e2e"]
    pieces = [s for s in result.segments if s.text.strip()]
    for s in pieces:
        print(f"{clock(s.start)[:8]}  {s.text}")
    if a.srt:
        with open(a.srt, "w", encoding="utf-8") as f:
            for i, s in enumerate(pieces, 1):
                f.write(f"{i}\n{clock(s.start)} --> {clock(s.end)}\n{s.text}\n\n")


if __name__ == "__main__":
    main()
