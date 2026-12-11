"""trap_check.py - check the 'viewer trap' of a narrated Short from its plan files, before rendering the final.

  python trap_check.py SHORT_DIR [--lines lines.json]

Reads SHORT_DIR/beats.json ("dur", "voice": [[wav, start_s], ...], optional "payoff_end" s) and SHORT_DIR/caps_spec.json ("bet": {"text"}),
measures each voice WAV and reports the four places where a Short leaks viewers:

  1 GATE      first spoken word; frame-0 text length (the swipe decision is made in ~1-2 s)
  2 PROMISE   does the opening set an expectation with a destination (manual: counter / countdown / "watch the ...")
  3 PACE      gaps between lines (a gap with nothing new is a 'pacing break'), share of the Short with voice
  4 LOOP      tail after the last word (end abruptly after the payoff) and the last line read into the first

Thresholds come from creator studies, not from YouTube (see the skill's section 1): first word <= 0.5 s (fail > 1.5),
gap <= 0.8 s (fail > 1.5 unless a deliberate hold with a visible change), tail <= 1.5 s (fail > 2.5),
frame-0 text 3-10 words.
"""
import json
import os
import sys
import wave


def wav_dur(path):
    with wave.open(path, "rb") as w:
        return w.getnframes() / float(w.getframerate())


def verdict(v, ok, fail, lower_is_better=True):
    if lower_is_better:
        return "PASS" if v <= ok else ("FAIL" if v > fail else "WARN")
    return "PASS" if v >= ok else ("FAIL" if v < fail else "WARN")


def main():
    d = sys.argv[1]
    lines_name = sys.argv[sys.argv.index("--lines") + 1] if "--lines" in sys.argv else "lines.json"
    beats = json.load(open(os.path.join(d, "beats.json"), encoding="utf-8"))
    caps = json.load(open(os.path.join(d, "caps_spec.json"), encoding="utf-8"))
    dur = float(beats["dur"])
    voice = [(os.path.join(d, w), float(t)) for w, t in beats["voice"]]
    spans = [(t, t + wav_dur(w)) for w, t in voice]
    bet = caps.get("bet", {}).get("text", "").replace("\n", " ")
    nw = len(bet.split())
    first = spans[0][0]
    gaps = [(spans[i][1], spans[i + 1][0] - spans[i][1]) for i in range(len(spans) - 1)]
    pay = float(beats.get("payoff_end", 0.0))       # a picture payoff after the last word (optional key)
    tail = dur - max(spans[-1][1], pay)
    talk = sum(b - a for a, b in spans) / dur
    out = []
    out.append(("1 GATE   first word at %.2f s" % first, verdict(first, 0.5, 1.5)))
    out.append(("1 GATE   frame-0 text %d words: '%s'" % (nw, bet), "PASS" if 3 <= nw <= 10 else "WARN"))
    for at, g in gaps:
        if g > 0.8:
            out.append(("3 PACE   %.2f s with no voice from %.2f s (needs a visible change there)" % (g, at),
                        verdict(g, 0.8, 1.5)))
    out.append(("3 PACE   voice covers %.0f %% of %.1f s" % (100 * talk, dur), verdict(talk, 0.7, 0.5, False)))
    out.append(("4 LOOP   tail after the %s %.2f s" % ("picture payoff" if pay > spans[-1][1] else "last word", tail),
                verdict(tail, 1.5, 2.5)))
    lp = os.path.join(d, lines_name)
    if os.path.exists(lp):
        L = json.load(open(lp, encoding="utf-8"))
        if isinstance(L, dict):
            L = L.get("lines", list(L.values()))
        L = [x if isinstance(x, str) else x.get("text", "") for x in L]
        out.append(("4 LOOP   read it aloud: '...%s' -> '%s'" % (L[-1][-60:], L[0][:60]), "LOOK"))
    out.append(("2 PROMISE is there a counter, countdown or 'watch the ...' by 3 s? (check the frames)", "LOOK"))
    worst = "FAIL" if any(v == "FAIL" for _, v in out) else ("WARN" if any(v == "WARN" for _, v in out) else "PASS")
    for m, v in out:
        print("%-5s %s" % (v, m))
    print("TRAP", worst)


if __name__ == "__main__":
    main()
