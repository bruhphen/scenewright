#!/usr/bin/env python3
"""SceneWright - turn one topic into a cinematic script scaffold.

Honest scope: this tool does NOT browse the web and does NOT write
dialogue by itself. It builds the structure a good short script
needs - research checklist, scene beats, shot list, voiceover slots
and timing - as `script.json` + `script.md`. You (or your AI agent,
using the skill in `skills/cinematic-script.md`) do the research
and fill every slot. Nothing here invents facts about your topic.

Usage:
    python3 scenewright.py "The sinking of the Titanic" \
        --genre documentary --minutes 3 --scenes 8
    python3 scenewright.py "A robot learns to cook" \
        --genre drama --minutes 1 --scenes 6 --characters "Milo, Ana"
"""

import argparse
import json
import math
import re
import sys

# A classic short-form arc. Each beat: (name, job, shot suggestion).
BEATS = [
    ("Hook", "Open on the strongest image or question. No intro, no logo.",
     "Extreme close-up or the single most dramatic wide shot"),
    ("Setup", "Who, where, when - in one breath. The audience must "
     "know the world before it breaks.", "Establishing wide, then faces"),
    ("Inciting incident", "The event that makes this story unavoidable.",
     "The moment it happens, held a beat longer than comfortable"),
    ("Escalation", "Each scene raises the cost. Nothing gets easier.",
     "Closer framing, faster cuts, details that prove the stakes"),
    ("Midpoint turn", "New information flips what the audience thought.",
     "A reveal shot: a document, a face, a door opening"),
    ("Crisis", "The worst point. The character (or the facts) seem beaten.",
     "Stillness. Let silence and sound design carry it"),
    ("Climax", "The decisive action or answer the whole script promised.",
     "The biggest, clearest shot of the piece"),
    ("Resolution", "What changed, and what it cost. End on an image, "
     "not a summary.", "Mirror the opening shot, now with new meaning"),
]

GENRES = ["documentary", "drama", "thriller", "comedy", "horror",
          "history", "explainer", "biopic"]

RESEARCH_CHECKLIST = [
    "Find 3 independent sources for every key fact (date, place, number).",
    "Write down where sources disagree - do not silently pick one.",
    "Separate FACT (sourced), INFERENCE (your reading) and FICTION "
    "(invented for drama). Label each scene.",
    "Check names, dates and numbers character by character before recording.",
    "If a person is alive or recently deceased, double-check anything "
    "that could harm their reputation.",
    "Keep the source list - it goes in the video description.",
]


def slugify(text):
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug or "untitled"


def build_script(topic, genre, minutes, scenes, characters):
    if scenes < 3:
        raise ValueError("A script needs at least 3 scenes (hook, middle, end).")
    if minutes <= 0:
        raise ValueError("--minutes must be positive.")
    total_seconds = int(round(minutes * 60))
    # Hook and climax get extra weight; the rest share what is left.
    weights = []
    for i in range(scenes):
        beat_index = min(i * len(BEATS) // scenes, len(BEATS) - 1)
        name = BEATS[beat_index][0]
        weights.append(1.4 if name in ("Hook", "Climax") else 1.0)
    raw = [total_seconds * w / sum(weights) for w in weights]
    durations = [max(3, int(math.floor(r))) for r in raw]
    # Fix rounding so the scenes add up to the requested runtime,
    # spreading the spare seconds across scenes instead of piling
    # them onto one.
    order = sorted(range(scenes),
                   key=lambda i: raw[i] - durations[i], reverse=True)
    idx = 0
    while sum(durations) < total_seconds:
        durations[order[idx % scenes]] += 1
        idx += 1
    while sum(durations) > total_seconds and max(durations) > 3:
        durations[durations.index(max(durations))] -= 1

    scene_list = []
    start = 0
    for i in range(scenes):
        beat_index = min(i * len(BEATS) // scenes, len(BEATS) - 1)
        beat, job, shot = BEATS[beat_index]
        scene_list.append({
            "scene": i + 1,
            "beat": beat,
            "start_seconds": start,
            "duration_seconds": durations[i],
            "job": job,
            "visual": shot + "  [replace with your researched, specific shot]",
            "voiceover": "[write 1-2 lines, ~"
                         + str(max(5, durations[i] * 2)) + " words max]",
            "dialogue": "",
            "fact_or_fiction": "fact | inference | fiction  [pick one]",
            "sources": [],
        })
        start += durations[i]

    return {
        "title": topic,
        "slug": slugify(topic),
        "genre": genre,
        "runtime_seconds": total_seconds,
        "characters": characters,
        "research_checklist": RESEARCH_CHECKLIST,
        "scenes": scene_list,
        "sources": [],
        "notes": "Generated scaffold by SceneWright. Every bracketed "
                 "slot must be replaced with researched, checked "
                 "material before recording.",
    }


def to_markdown(script):
    lines = [
        "# " + script["title"],
        "",
        "- Genre: " + script["genre"],
        "- Runtime: " + str(script["runtime_seconds"]) + " seconds",
        "- Characters: " + (", ".join(script["characters"]) or "[add names]"),
        "",
        "## Research checklist (do this first)",
        "",
    ]
    lines += ["- [ ] " + item for item in script["research_checklist"]]
    lines += ["", "## Scenes", ""]
    for s in script["scenes"]:
        lines += [
            "### Scene %d - %s (%ds-%ds)" % (
                s["scene"], s["beat"], s["start_seconds"],
                s["start_seconds"] + s["duration_seconds"]),
            "",
            "- Job: " + s["job"],
            "- Visual: " + s["visual"],
            "- Voiceover: " + s["voiceover"],
            "- Dialogue: " + (s["dialogue"] or "[none / add]"),
            "- Fact or fiction: " + s["fact_or_fiction"],
            "- Sources: " + (", ".join(s["sources"]) or "[add URLs]"),
            "",
        ]
    lines += ["## Sources", "", "[paste every source URL here]", ""]
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Build a cinematic script scaffold (script.json + script.md).")
    parser.add_argument("topic", help='e.g. "The sinking of the Titanic"')
    parser.add_argument("--genre", default="documentary", choices=GENRES)
    parser.add_argument("--minutes", type=float, default=3.0)
    parser.add_argument("--scenes", type=int, default=8)
    parser.add_argument("--characters", default="",
                        help='comma-separated, e.g. "Milo, Ana"')
    parser.add_argument("--out", default=".",
                        help="output directory (default: current folder)")
    args = parser.parse_args(argv)

    characters = [c.strip() for c in args.characters.split(",") if c.strip()]
    try:
        script = build_script(args.topic, args.genre, args.minutes,
                              args.scenes, characters)
    except ValueError as exc:
        print("Error: " + str(exc), file=sys.stderr)
        return 2

    import os
    os.makedirs(args.out, exist_ok=True)
    json_path = os.path.join(args.out, "script.json")
    md_path = os.path.join(args.out, "script.md")
    with open(json_path, "w", encoding="utf-8") as fh:
        json.dump(script, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    with open(md_path, "w", encoding="utf-8") as fh:
        fh.write(to_markdown(script))

    print("Topic   : " + script["title"])
    print("Scenes  : %d over %d seconds" % (len(script["scenes"]),
                                            script["runtime_seconds"]))
    print("Wrote   : " + json_path)
    print("Wrote   : " + md_path)
    print("Next    : do the research checklist, then fill every "
          "[bracketed] slot - or hand script.json to your AI agent "
          "with skills/cinematic-script.md.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
