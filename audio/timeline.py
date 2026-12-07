# Hans Hedtoft picture/sound timeline. DUR is the measured
# voice.wav duration; every beat is anchored to words.json (sentence-by-sentence
# estimated timings) and sentences.json (exact sentence starts).
import json
import os
import wave

FPS = 30
_HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(_HERE)
VOICE = os.path.join(ROOT, "voice", "voice.wav")


def _voice_dur():
    with wave.open(VOICE, "rb") as w:
        return w.getnframes() / w.getframerate()


DUR = _voice_dur()                       # 67.599 s (measured)
TOTAL = int(round(DUR * FPS))
fr = lambda f: f / FPS

WORDS = json.load(open(os.path.join(ROOT, "voice", "words.json"), encoding="utf-8"))


def word_start(word, occurrence=0):
    """start time of the n-th occurrence of a word in words.json"""
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["start"])


def word_end(word, occurrence=0):
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["end"])


# sentence starts (exact, from sentences.json) -- the reliable anchors
SENT = {0: 0.0, 1: 4.705, 2: 9.653, 3: 14.979, 4: 20.735, 5: 25.872, 6: 31.224, 7: 36.658, 8: 39.099, 9: 42.079, 10: 44.035, 11: 47.77, 12: 49.888, 13: 53.353, 14: 57.843}

# ---- anchors from the narration (words.json / sentences.json) ----
# Legacy names kept so music.py / sfx.py / mix.py need no structural changes.
HOOK_END = SENT[1]                       # setting: left Copenhagen
SETTING_END = SENT[3]                    # reached Greenland in record time
HOOP = SENT[4]
SLIP = SENT[4]                           # aboard: passengers, crew, archives
BURST_SENT = 28.229                     # "struck" an iceberg
BURST = 28.229
NOWARN = SENT[5]
BLAST = SENT[6]                          # rescue ships searched (empty sea)
WALL = SENT[6] + 1.5
GALLONS = 36.422                         # all 95 lost (quiet)
WAVE = SENT[6]                           # rescue ships search
TEA = SENT[9]                            # egg box
WAKE = SENT[11]
SNAP = 28.229                            # iceberg impact
DIED2 = SENT[12]
LUCKILY = SENT[7]
UNLUCKY = SENT[8]
VAT = SENT[9]
HOOPS = SENT[9]
STRAIN = SENT[8]                         # damage stays inside them
BALLOON = SENT[9]                        # egg-box analogy
POP = SENT[10]                           # water crossing every wall
AFTER = SENT[11]                         # search ended / airfield reopened
CENTURY = SENT[13]
THEATRE = SENT[13]                       # lifebuoy ashore in Iceland
STILL = SENT[14]                         # church + Copenhagen memorial
END = DUR

# music dropout: silent from the iceberg impact through the search,
# returning at "Luckily" (deadpan double line).
QUAKE = BURST_SENT
DROPOUT_START = QUAKE
RETURN = LUCKILY
CRASH = SNAP
BOWL_ANALOGY = BALLOON
LAKE = THEATRE

# music sections (name, start, end) — also the mix level-automation sections.
# "action" is the 2 s build into the burst (snare roll into the dead stop);
# the burst itself is the dropout.
SECTIONS = [
    ("hook", 0.0, HOOK_END),
    ("setting", HOOK_END, SETTING_END),
    ("action", SETTING_END, QUAKE),
    ("dropout", QUAKE, RETURN),
    ("return", RETURN, BOWL_ANALOGY),
    ("bowl", BOWL_ANALOGY, AFTER),
    ("consequence", AFTER, LAKE),
    ("callback", LAKE, DUR),
]


def words(path):
    return json.load(open(path, encoding="utf-8"))
