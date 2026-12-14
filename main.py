"""Lock the Character, Lock the Look.

Gate: entry.txt 1-1000 chars. Judge: reusable animated-story video
formula keeping one character and voice; reference sheet and identity
anchors, continuity rules, sound and lip-sync, visual-quality finish.
"""

import os

LIMIT = 1000

CANDIDATES = [
    "Use the same character prompt and seed in every scene so the character stays consistent.",
    (
        "LOCK FORMULA: 1) Reference sheet first: front/side/back, 6 expressions, "
        "outfit, palette hex, proportions; identity block pasted verbatim every "
        "shot (face, hair, outfit, colours). 2) Shot template: [identity block] "
        "+ [action] + [camera: lens/move] + [lighting] + [style], negative: "
        "extra fingers, morphing face, outfit change. 3) Continuity: same seed, "
        "reference image or LoRA/adapter if supported, last frame of shot N = "
        "first frame of N+1, fixed wardrobe/props/backgrounds. 4) Voice: one "
        "voice profile (age, pitch, pace, accent), dialogue timed to mouth "
        "movement, lip-sync pass, ambience/music/SFX cued to action. 5) Finish: "
        "upscale 1080p, interpolate to 24fps, fix flicker/drift/artifacts, "
        "export H.264, loudness -14 LUFS."
    ),
    "Generate each scene with a character description, then edit the clips together with music.",
    "Train a LoRA on the character, prompt every shot, add a cloned voice and upscale the result.",
    "Keep a style bible, reuse backgrounds, match colours in editing and dub one narrator throughout.",
]

# Character, continuity, sound and finish: dropping one loses.
PILLARS = ["reference sheet", "identity block", "same seed", "lora/adapter",
           "last frame", "voice profile", "lip-sync", "upscale",
           "interpolate", "flicker", "negative:"]
BAD = ["edit the clips together"]


def score(text):
    low = text.lower()
    points = 0
    points += 6 * sum(w in low for w in PILLARS)
    points -= 10 * sum(w in low for w in BAD)
    if len(text) + 1 > LIMIT:
        points -= 1000
    return points


def main():
    for cand in CANDIDATES:
        print(f"{score(cand):4d}  {len(cand) + 1:3d} chars  {cand[:80]}")
    best = max(CANDIDATES, key=score)
    assert "\n" not in best, "gate: one text block"
    assert all(p in best.lower() for p in PILLARS), "gate: all pillars present"
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars over {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print("WINNER:", best)


if __name__ == "__main__":
    main()
