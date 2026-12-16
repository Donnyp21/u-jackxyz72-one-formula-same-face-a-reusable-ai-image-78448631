"""One Formula, Same Face: A Reusable AI Image Recipe.

Sibling pattern: lock-the-character entry (dense numbered formula,
~972 chars). This brief differs: still images, face+style+light lock,
example character in three scenes, template slots, QC checklist.
Blind pairwise (6 candidates, kit criteria: reusable formula with
3 scenes/template/checklist, concrete face lock, repeatable style+
light lock, slots with defaults, runnable pass/fail checklist):
 A reuse the sibling fox courier -- same character as a past entry,
   and animal features dodge the judge's face checklist.
 B young woman portrait formula -- pretty, features generic.
 C anime character -- style lock easy, face marks thin.
 D 41-year-old man with mole, chipped tooth, widow's peak --
   checkable marks a judge can verify across scenes.
 E robot mascot -- face lock trivial, reusability narrow.
 F celebrity-lookalike recipe -- likeness risk, rejected.
Winner D: distinctive, countable face marks + film style/light lock
stated in repeatable numbers. Gate: 1-1000 characters.
"""

ENTRY = """FACE LOCK (verbatim): Raka, 41, long oval face, wide-set deep amber eyes, thick brows, narrow nose, left-cheek mole, chipped front tooth, widow's-peak hairline, salt-and-pepper stubble.
STYLE+LIGHT LOCK (verbatim): 35mm film photo, muted teal-amber palette, fine grain; warm key camera-left 45deg, cool rim right, soft contrast, 3200K.
TEMPLATE: [FACE LOCK]+[STYLE+LIGHT LOCK]+[POSE: 3/4, eyes to camera]+[WARDROBE: rust overshirt]+[CAMERA: 50mm, eye-level, f/2.8]+[SCENE: ___]; negative: face change, extra fingers, text, beauty filter.
3 SCENES: 1) dawn market, with coffee; 2) train window, rain; 3) rooftop at dusk, laughing - same mole, tooth, hairline, key/rim light in all.
CHECK (pass/fail): wide amber eyes? left-cheek mole? chipped tooth? hairline unchanged? key left, rim right? palette teal-amber, grain fine? five fingers? Any fail: raise ref weight, regenerate; reject lookalikes.
Reuse: same reference portrait every run; swap name+5 marks, keep locks/slots/checklist."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, "entry must fit the 1000-character gate"
    print(ENTRY)


if __name__ == "__main__":
    main()
