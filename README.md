# Restoration AI Skills

**Claude skills for property restoration and insurance-repair work.**
Turn messy field notes, moisture logs, and walkthroughs into clean, defensible documentation — in seconds.

Built by [Restored Technology](https://restoredtechnology.com) — an AI software studio founded by a 26-year restoration industry veteran.

<!-- Replace with a 20-second GIF: messy notes in → polished report out -->
<!-- ![demo](docs/demo.gif) -->

---

## Why this exists

Restoration crews lose hours every week rewriting the same information: first-call notes into a loss summary, moisture readings into a drying report, a walkthrough into a scope. These skills teach Claude how the industry actually documents a job, so the first draft comes out right.

## Skills

| Skill | What it does | Input | Output |
|---|---|---|---|
| [`loss-intake-summarizer`](skills/loss-intake-summarizer) | Turns first-call notes, texts, or voicemail transcripts into a structured loss summary | Raw notes | Loss summary + missing-info list |
| [`drying-report`](skills/drying-report) | Turns daily moisture and atmospheric readings into a drying narrative with goals met / not met | Moisture log | Drying report + GPP calculations |
| [`scope-narrative`](skills/scope-narrative) | Turns a room-by-room walkthrough into an adjuster-friendly scope of work | Walkthrough notes | Scope narrative by room |
| [`supplement-request`](skills/supplement-request) | Drafts a supplement for work found after the estimate was approved, with the reason and evidence for each item | Approved scope + new findings | Supplement request |
| [`photo-captions`](skills/photo-captions) | Captions job photos consistently and lists the shots a reviewer will ask for | Photo list + tech notes, or photos | Photo log + missing-shot list |
| [`temp-power-load`](skills/temp-power-load) | Plans drying equipment across the building's circuits so nothing trips | Equipment amps + breaker list | Circuit plan + calculations |

More coming: customer update writer, job closeout pack.

## Quick start

### Claude.ai / Claude desktop
1. Download the folder for the skill you want (e.g. `skills/drying-report`).
2. Zip it and upload it under **Customize → Skills → + → Upload a skill** (the zip must contain the skill folder itself, not a bare SKILL.md).
3. Ask Claude: *"Here's my moisture log for the Smith job — write the drying report."*

### Claude Code
```bash
git clone https://github.com/Restore-Technology/restoration-ai-skills.git
cp -r restoration-ai-skills/skills/* ~/.claude/skills/
```

### Claude API
Point the Skills API at any folder under `skills/`. Each folder is a self-contained skill with a `SKILL.md`.

## Try it with the examples

Every skill ships with an `examples/` folder containing a realistic input and the output it should produce. All the examples follow one fictional job, a dishwasher leak at 88 Birch Ln, from the first call through drying, scope, photos, power, and supplement. Paste an input into Claude with the skill enabled and compare.

## Ground rules these skills follow

- **Never invent facts.** Missing information is flagged, not guessed.
- **Document what was observed, not what's assumed.** Causes, categories, and classes are stated as "reported" or "observed" with the basis.
- **Write for the adjuster.** Clear justification for every line of work.
- **Vendor-neutral.** No dependency on any estimating, monitoring, or job-management platform.

These skills are drafting aids. The restorer of record is responsible for verifying all readings, classifications, and scope against applicable standards, local codes, and carrier guidelines.

## Contributing

Restoration pros and developers are both welcome. Good contributions:
- New skills for common restoration paperwork
- Better example files (anonymized real-world jobs are gold)
- Corrections from field experience

Open an issue describing the workflow first, then a PR.

## License

MIT — use it in your shop, your software, or your training program.

---

**Want this built into your operation?** Restored Technology builds AI tools for restoration contractors, TPAs, and property managers → [restoredtechnology.com](https://restoredtechnology.com)
