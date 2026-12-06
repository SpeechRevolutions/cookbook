"""Generate ready-to-use SRT and WebVTT subtitle files.

Setting `output_type` to "srt" or "vtt" returns fully formatted subtitle
bytes from the server — no client-side cue formatting needed. This is the
quickest way to get a subtitle file. The server groups consecutive words into
readable cues: at most two lines of 42 characters and 7 seconds per cue, with a
new cue at a pause of more than a second or at the end of a sentence. Speaker
labels are off by default (a paid add-on, +$0.02 per audio hour): pass
`speaker_labels=True` and no cue spans two speakers, with each cue's first line
starting with "SPEAKER_N: " (lines are wrapped at 42 characters before the
speaker prefix is added, so that first line can be longer than 42).

See speaker_labelled_srt.py to build speaker cues yourself (e.g. with real
names), or subtitles_by_word_count.py for shorter, fixed-length cues.

    python generate_srt_and_vtt.py movie.mp4
"""

import argparse
from pathlib import Path

from speechrevolutions import SpeechRevolutions


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audio")
    parser.add_argument("--out-stem", help="defaults to the input filename without extension")
    args = parser.parse_args()

    stem = args.out_stem or Path(args.audio).stem
    client = SpeechRevolutions()

    srt = client.transcribe(args.audio, output_type="srt")
    srt_path = srt.save(stem)
    print(f"wrote {srt_path}")

    vtt = client.transcribe(args.audio, output_type="vtt")
    vtt_path = vtt.save(stem)
    print(f"wrote {vtt_path}")


if __name__ == "__main__":
    main()
