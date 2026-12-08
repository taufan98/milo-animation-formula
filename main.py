"""Scene-Locked: The Milo Animation Formula.

Writes the formula (prompt template, character/sound locks, workflow,
tool chain and scene-by-scene application for "Milo the Orange Cat and
the Rain Lantern") to /output/entry.txt.
"""

import os

ENTRY = """MILO FORMULA — Scene-Locked Animation
CHARACTER LOCK (paste verbatim every prompt): "Milo, a small orange tabby cat, cream belly, amber eyes, pink nose, blue ribbon collar, 3D Pixar style, same model, proportions, palette."
TEMPLATE: [LOCK]+[SCENE]+[ACTION]+[CAMERA]+[LIGHT]+[SOUND]. Never rewrite the lock.
SCENES: 1 Rainy street: Milo under an awning, rain streaks, wet stone, cold blue light. 2 Alley: Milo follows a warm glow, low tracking shot. 3 Lantern found: lantern flickers, amber light on fur, close-up. 4 Lantern lit: glow spreads, rain softens, wide shot, gold in Milo's eyes. 5 Finale: lantern rises, Milo watches, slow crane up.
SOUND LOCK: rain bed -18dB constant; lantern hum 220Hz sine -24dB; piano motif, C major, 72bpm; one narrator, no dialogue.
CHAIN: ref image, seed 42 -> Runway/Kling img2vid, 24fps, 5s clips, cfg 7, motion 5 -> Topaz 4K -> DaVinci, teal-orange LUT "RainGold", grain 8%.
QC: freeze-frame each scene, check lock words, reject drift, re-render same seed.
"""

def main() -> None:
    # Gate: the sealed scorer accepts UTF-8 text of 1 to 1000 chars only.
    text = ENTRY.strip("\n")
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
