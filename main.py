#!/usr/bin/env python3
"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes the formula text to /output/entry.txt. Pure standard library,
deterministic: the same bytes on every run.
"""

import os

ENTRY = """FORMULA: LOCKED-CHARACTER ANIMATION v1
TEMPLATE: "[STYLE] | [CHARACTER] | [ACTION] | [SETTING] | [LIGHT] | seed 4177, ref Milo_ref.png | 9:16 24fps | motion 4 | --no morph, limbs, text"
CHARACTER LOCK: sheet "Milo: small orange tabby, big green eyes, blue knitted scarf, round face." Same sheet+seed+ref EVERY scene; reject frames where scarf/eyes change.
SOUND LOCK: Milo voice "Warm Meow" (ElevenLabs, ID locked); SFX rain loop -18dB; score piano 72BPM, same stems every scene.
QUALITY LOCK: 9:16 720x1280 24fps Pixar-style 3D, soft warm light, motion 4/10, denoise 0.35, no shake.
TOOLS: Runway Gen-4 video + ElevenLabs voice + CapCut assemble.
WORKFLOW: 1 lock sheet/seed/ref 2 gen scene 3 check vs ref 4 regen fails 5 add sound 6 export.
SCENES: S1 Milo walks alone in gentle rain, lantern unlit. S2 lantern glows warm gold, rain turns to sparkles. S3 Milo shares light with friends under one big umbrella.
HANDOFF: carry seed+ref+voice+style to next scene; change only ACTION+SETTING lines."""

OUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip() + "\n"
    out_dir = os.path.dirname(OUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {OUT_PATH} ({len(text)} chars)")


if __name__ == "__main__":
    main()
