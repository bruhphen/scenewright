# SceneWright 🎬

**One topic in, a cinematic script out — researched first, written
scene by scene, delivered as `script.md` + `script.json`.**

Free and open-source. No API key, no installs: the Python tool runs
offline, and the writing skill works with Claude Code, Claude, or
any AI agent you already use.

> ⚠️ **Honest note first.** The viral version of this looks like
> magic: type "Titanic", get a finished film script. The magic is
> two ordinary parts done in the right order — (1) real research
> with sources, (2) a fixed scene arc so nothing rambles.
> SceneWright gives you both parts openly: a scaffold generator
> plus copy-paste skills. It does **not** browse the web by itself
> and it does not invent facts; your agent does the research with
> the skill below, and every scene gets labelled
> fact / inference / fiction so you always know what you are
> publishing.

---

## The 30-second explanation

1. **Scaffold** — `scenewright.py` turns your topic, genre and
   runtime into 8 timed scenes on a proven arc:
   Hook → Setup → Inciting incident → Escalation → Midpoint turn →
   Crisis → Climax → Resolution.
2. **Research** — before any writing, collect 3 independent
   sources per key fact. Disagreements stay visible.
3. **Write** — paste `skills/cinematic-script.md` into your AI
   agent with the topic; it researches, then fills every scene:
   visual, voiceover, dialogue, sources.
4. **Check** — run `skills/research-checklist.md` before recording.
   Numbers twice, quotes verbatim or not at all.

## Quick start (3 commands)

You need Python 3.10+. Nothing to install.

```bash
git clone https://github.com/bruhphen/scenewright
cd scenewright
python3 scenewright.py "The sinking of the Titanic" --genre history --minutes 1 --scenes 8
```

Real output:

```text
Topic   : The sinking of the Titanic
Scenes  : 8 over 60 seconds
Wrote   : ./script.json
Wrote   : ./script.md
Next    : do the research checklist, then fill every [bracketed] slot - or hand script.json to your AI agent with skills/cinematic-script.md.
```

Then open `script.md`: a research checklist, then 8 scenes with
timings that add up to exactly your runtime, each with its job,
a shot suggestion, a voiceover word budget (~2 words per second,
so lines actually fit when spoken), and slots for sources.

## The full workflow (topic → finished script)

### 1. Generate the scaffold

```bash
python3 scenewright.py "A robot learns to cook" \
    --genre drama --minutes 1 --scenes 6 --characters "Milo, Ana"
```

Options: `--genre` (documentary, drama, thriller, comedy, horror,
history, explainer, biopic), `--minutes`, `--scenes` (3 minimum),
`--characters`, `--out` for the output folder.

### 2. Hand it to your AI agent with the skill

Open [`skills/cinematic-script.md`](skills/cinematic-script.md),
paste it into Claude Code / Claude / your agent, and add your
topic, genre, runtime and scene count at the end. The skill forces
the order that matters: research with sources first, arc second,
full scenes third, `script.md` + `script.json` last — with a hard
rule against inventing facts, quotes, dates or numbers.

### 3. Verify before you record

Run [`skills/research-checklist.md`](skills/research-checklist.md):
three sources per fact, numbers checked digit by digit, invented
dialogue labelled fiction, source URLs kept for the description.

## Examples

- [`examples/titanic-scaffold.md`](examples/titanic-scaffold.md) /
  [`examples/titanic-scaffold.json`](examples/titanic-scaffold.json)
  — exactly what the tool generates for the Titanic topic.
- [`examples/titanic-script.md`](examples/titanic-script.md) — a
  finished 60-second version written for this repo, every scene
  labelled fact / inference / fiction. Copy that labelling habit.

## What each file does

| File | What it is |
| --- | --- |
| `scenewright.py` | Offline scaffold generator (stdlib only) |
| `skills/cinematic-script.md` | Copy-paste skill: research → arc → full script |
| `skills/research-checklist.md` | Fact-check pass before recording |
| `examples/` | Titanic scaffold + finished example |
| `tests/test_scenewright.py` | 7 tests: timings add up, scenes contiguous, CLI writes both files |

Run the tests:

```bash
python3 -m unittest discover -s tests
```

## Honest limits

- The Python tool does not research or write dialogue. It builds
  structure and timing; the skill + your agent do the writing.
- AI research can still be wrong. The checklist reduces risk; it
  does not remove it. You are the publisher - check before posting.
- Invented scenes about real people must stay labelled fiction.
- A good script is not a good video: voice, visuals and editing
  still decide whether people watch.

## FAQ

**Do I need Claude specifically?**
No. The skills are plain Markdown prompts; any capable AI agent
can follow them. Claude Code is handy because it can write the
`script.json` / `script.md` files directly.

**Can I use it for fiction?**
Yes - pick `--genre drama` (or thriller/horror/comedy) and label
scenes fiction. The research step becomes world-building notes.

**Why `script.json` as well as Markdown?**
So other tools can consume it: voiceover generators, shot-list
apps, video pipelines. Timings and sources stay machine-readable.

**Is it really free?**
Yes. MIT licence, no API key, no account. Your AI agent's own
costs (if any) are yours.

## Licence

MIT - see [LICENSE](LICENSE). Made by
[@bruhphen](https://github.com/bruhphen) - free AI tools, daily.
