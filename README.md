# DeViDa

Technology news for developers, every day, in **simple English**.

Read it or listen to it here: **https://programever.github.io/devida/**

Everything is written in simple English on purpose. Short sentences, common
words, and every technical word explained the first time it appears. Iker reads
and listens in English as a second language, so simple English is the point of
this project, not a nice extra. The rules the writer follows are in `prompt.md`.

This is a small personal project. It runs on one Ubuntu box at home, once a day,
and it costs nothing to run.

---

## What one run does

1. **Reads the news.** It reads 69 news feeds from around the world. The list is
   in `feeds.txt`, one feed per line with its topic. A broken feed is skipped and
   the run carries on. Only stories from the last 24 hours are kept. Many of the
   feeds are GitHub release feeds, which only ever say "a new version is out".
   See "Where the stories come from" below.
   New videos of the IBM Technology YouTube channel are read too. They skip
   the picking rules and are always shown; see "YouTube videos, always shown".
2. **Picks the stories.** Since 2026-10-21 there is an extra topic, **AI
   workflow**: how people build software with AI, from a business idea to
   deployment. It was **added on top** of the other news, not instead of it, and
   there is **no limit per topic** (Iker, 2026-10-24). Workflow stories are shown
   first. See "AI workflow, added on top" below. Every other story must be about
   **a new thing a developer can actually use**, and the drop list in "Only new
   things" still holds.
   `STORY_COUNT` is a **maximum**, not a target, so most
   days have far fewer. No source may give more than two stories in one day. If
   Claude fails, the code falls back to a simple word score that follows the same
   rule. A story is never used twice; `out/seen.json` remembers used stories for
   45 days.
3. **Writes the content.** For each story Claude writes a plain English title and
   a longer plain English description, and keeps the address of the original
   article. The wording Claude is told to follow is in `prompt.md`, which anyone
   can edit without touching code. The model is always Claude Opus
   (`claude-opus-5`); this is fixed in the code and cannot be changed from the
   `.env` file, because Iker asked on 2026-09-22 that DeViDa never uses Fable.
   Each story also keeps the date it was
   published, shown under its title **on the page only**. The voice never reads
   a story's date out loud — Iker asked for that on 2026-09-16, because hearing
   a date before every story gets in the way of listening. A feed that gives no
   date simply shows no date line.
4. **Makes the sound.** All the stories are read out by edge-tts, Microsoft's
   free voice, and joined into one mp3 file for the day. The voice reads a
   little slower than normal, which is much easier to follow in a second
   language. If Microsoft fails, the day is still published, just without sound.
5. **Builds the page.** One plain HTML file holding the last 7 days.
6. **Publishes.** See "How publishing works" below.

## Haba mark

The page marks Read in Iker's habit page Haba after 3 minutes on it (Iker,
2026-10-21). The time counts while the page is on the screen, and also while
the sound plays, even with the phone locked. It marks at most once per day.
Rebo does the same, so a day with both still gives one mark. The script is
`assets/haba-read.js`. It is a copy, made in the Haba repo
(`haba/shared/README.md` says how). Do not edit it here.

## Topics, and the 24 hour rule

| Topic | Place | What it is |
|---|---|---|
| AI workflow (`flow`) | Shown first | How people build software with AI, from a business idea to deployment. Practical guides, real teams, real results. |
| AI (`ai`) | Second | New AI models, AI tools, coding agents and AI products. Any new model people can download and run counts. |
| Web (`web`) | Third | Browsers, HTML, CSS, JavaScript. |
| TypeScript (`ts`) | Fourth | TypeScript, Node, Deno, Bun, and the tools around them. |
| Dev tools (`dev`) | Fifth | Databases, cloud, build tools, editors, languages. |

There is no limit per topic. The only limits are: at most two stories from one
source, and at most `STORY_COUNT` stories in total.

**Every topic looks back exactly 24 hours.** Anything older is ignored. Iker
asked for this on 2026-09-16: only what really happened since yesterday.

Elm and mobile development were dropped on the same day.

### Know the cost of the 24 hour rule before you change anything

The official web and TypeScript blogs post only a few times a year. Measured on
2026-09-16, with a 24 hour window:

| Source | Topic | Newest post that day |
|---|---|---|
| web.dev | Web | 110 days old |
| MDN | Web | 93 days old |
| developer.chrome.com | Web | 86 days old |
| totaltypescript.com | TypeScript | 510 days old |
| Microsoft TypeScript blog | TypeScript | 69 days old |

In the same 24 hours AI gave 31 stories, web gave 0 and TypeScript gave 1.

So **most days will be AI and dev tools**. That is expected, not a bug. Iker was
shown these numbers and chose it, because he would rather see a short honest page
than read a story he already saw last week. The quiet official blogs are still in
the list so that a real release is caught on the day it happens.

Do not quietly widen the windows to make the page look fuller.

## AI workflow, added on top

Iker on 2026-10-21: *"I very prefer to read Devida's news about AI workflow which
should be specific about IT development from business idea -> deployment."*

So a new topic, **AI workflow**, was added: how people really build software
with AI at each step, from the idea, to planning, design, code, review and
testing, to deployment and production. A workflow story must be practical: real
steps, a real example, real code or real results. Pure opinion about "the future
of coding" is still dropped.

**The first version of this change was wrong.** On 2026-10-21 it also put limits
on the other topics: at most four AI stories and at most three web, TypeScript
and dev stories a day, and a general AI model was dropped if it said nothing
about coding. The page went down to three stories on some days. Iker on
2026-10-24: *"I want to add AI workflow, not because of AI workflow and we remove
other!"* So on 2026-10-24 the limits were removed and the old keep rules for AI,
web, TypeScript and dev came back. **Do not bring back a limit per topic.**

What is left of the 21 October change:

- `prompt.md`, section `## plan`, tells Claude about the five topics, and that
  workflow is added on top and never replaces a good story of another topic.
- `pipeline/plan.py` puts the page in topic order, workflow first
  (`by_topic_order`). When Claude is down, the backup picker scores workflow
  feeds with their own word list (`WORKFLOW_WORDS`), because a workflow article
  rarely says "release".

The 24 hour rule still holds for every topic. Workflow writers post less often
than release feeds, so some days will have only one or two workflow stories, or
none. That is expected. Do not widen the window without asking Iker.

## Only new things

Iker on 2026-09-19: *"I dont like news about security, or politic, or something
like that, I want new tech, new product, new package."* And: *"5 or 10 or even 1
is not an issue. I want it must be good."*

So the page keeps only stories about a new thing somebody can use, and drops
everything else, however big the story is. The full keep and drop lists are in
the `## plan` section of `prompt.md`, where Iker can edit them without touching
code.

**Dropped, always:** money and funding news, politics and government, security
holes and hacks, opinion pieces and essays, podcasts and interviews, conference
adverts, company gossip, benchmark arguments between projects, and an old link
that somebody shared today.

Measured on 2026-09-19: of 57 stories from the feeds in 24 hours, the old rules
took 15 and the new rules took 6. Only 4 of the 34 AI stories that day were about
a new thing at all. The AI feeds, TechCrunch and The Verge above all, mostly
write about the AI *business*: who raised money, who said what, which law is
coming. That is why so much is dropped.

**A short day is the goal, not a fault.** One good story is a good day. Do not
add a rule that tops the list back up to a number.

**No source may give more than two stories in one day.** Some blogs, the
JetBrains blog above all, post about their own tools every day. Without this cap
a short day turns into one company's newsletter. `pipeline/plan.py` enforces it
in code (`cap_per_source`), and `prompt.md` asks Claude for it too.

If a day has nothing good at all, the run stops with a clear message and the page
keeps yesterday. That is correct, not a crash.

## Where the stories come from

**Added on 2026-10-21 for AI workflow**, each one checked alive that day: the AI
section of the GitHub blog, Addy Osmani's blog and the AI section of InfoQ, as
`flow`. Simon Willison, Martin Fowler and The Pragmatic Engineer moved to `flow`,
because they write a lot about building software with AI. For AI tools: the
release feeds of Claude Code and OpenAI Codex, and the Cursor changelog, as `ai`.
Checked and not added: Aider (no release since February), Cline (mostly internal
tags), Latent Space (mostly general AI news), Kent Beck's Tidy First (blocks the
box), and the Anthropic and Claude blogs (no feed).

The rest of this section is the history of the list before that.

The feed list was rebuilt on 2026-09-19, after Iker said the page should only
carry new things.

**What was added: 29 feeds that only announce new things.** Most are GitHub
release feeds (`.../releases.atom`) for tools people really use: React, Next.js,
Svelte, Vue, Tailwind, TypeScript, Deno, Bun, Biome, Rust, Go, VS Code, Neovim,
Zed, the GitHub command line tool, uv, ruff, Redis, Grafana, Polars, Docker
Compose, Ollama, vLLM and Hugging Face transformers. Plus the Rust blog, the Go
blog, the PostgreSQL news page, the Google AI blog, the Gemini blog and the
Mistral blog.

**A GitHub release feed also carries every test build**: `v3.6.0-rc.9`,
`v16.4.0-canary.36`, `nightly: ...`, `collab-staging: ...`. A busy project can
post ten of those in a day and bury the real release. `pipeline/crawl.py` drops
them (`_is_prerelease`). The filter runs **only on GitHub release feeds**,
because a company blog post may honestly be called "Gemini 3.8 preview" and that
is real news. Every pattern has its own check in `selftest.py`.

**What was removed: The Verge AI feed.** On 2026-09-19 it gave 5 stories and not
one was about a new thing: a governor, Hollywood, a flood warning, an essay.

**What was deliberately not added**, all checked on 2026-09-19:

| Feed | Why not |
|---|---|
| llama.cpp releases | Ten builds a day, named `b11046`. Pure noise. |
| NVIDIA deep learning | Nothing in 30 days. |
| helix editor | Nothing in over a year. |
| sqlite releases | Only internal branch tags, not real releases. |
| astro releases | One package of a big repo at a time, ten a month. |
| ghostty releases | Only a nightly build. |
| langchain releases | Ten small patch versions a month. |

Anthropic, Meta AI and Mistral have no working news feed at their own address;
`mistral.ai/rss.xml` does work and is used. Do not re-add a dead one without
checking it first.

**TechCrunch and Ars Technica were kept on purpose**, even though most of what
they write is AI business news that gets dropped. They are the only sources that
cover a big company's product launch, and on 2026-09-19 they gave 2 of the day's
best stories. The filter throws their noise away at no cost.

**The topic shown on the page comes from Claude, not from the feed.** A story
arrives labelled with the topic of the feed it came from, which is often wrong: a
new AI model shared on Lobsters arrives as `dev`. The topic is printed on the
page and read out loud, so Claude is asked what the story is really about and
that answer wins (`retopic` in `pipeline/plan.py`).

Result on 2026-09-19, same day, same hour: the old feeds and old rules gave 15
stories with politics, hacking and opinion in them. The new feeds and new rules
gave 10, every one about a new release, product, package or model.

## YouTube videos, always shown

Added on 2026-12-09. Iker likes the **IBM Technology** YouTube channel, but has no
time to watch every video. So every new video of that channel becomes a normal
DeViDa story: one simple English title and one description, read out by the
voice like every other story.

Iker on 2026-12-09: *"please dont apply devida rule to this channel, as long as
they have new video we will display it in devida"*. So these videos:

- **skip the picker.** Claude does not choose them, and the "only new things"
  drop list does not apply. Every new video is shown.
- **do not count** toward `STORY_COUNT`, and the limit of two stories per source
  does not apply. Three videos in a day means three stories.
- look back **48 hours** ("today and yesterday"), not 24. The run is at 03:00
  Vietnam time and the channel posts in the evening. `out/seen.json` makes sure a
  video is never shown twice.

How it works (`pipeline/youtube.py`): YouTube gives every channel a simple feed of
its newest videos. For each new video the code reads the **subtitles** (the text
of what people say) with the small `youtube-transcript-api` package. It reads text
only, never downloads the video and needs no YouTube login. Claude writes the
story from the subtitles; a video without subtitles is written from its own
description. Claude also gives the video its topic, because a video did not go
through the picker that normally does this.

**Page order (Iker chose this on 2026-12-09):** still topic order, AI workflow
first. Inside each topic, every story, article or video, is sorted by its date,
newest first (`page_order` in `pipeline/content.py`). Before this, the order inside
a topic was Claude's best story first.

On the page a video has a second tag, "Video", next to its topic tag (Iker,
2026-12-09). The voice does not say it.

To add another channel: add its name and channel id to `CHANNELS` in
`pipeline/youtube.py`. Only do that when Iker asks.

## How publishing works, and why

This repository has two branches, and they are treated very differently.

**`main` holds the code.** It is only text files, so it stays small.
**`main` is always exactly one commit, and force-pushing it is allowed.** Iker
gave standing permission on 2026-09-16 and confirmed it again the same day:
"We should just always have 1 commit. It is ok." Keep it that way. Do not ask
before doing it; just run `selftest.py` first, and never squash away work that
has not been pushed anywhere else. The daily run never touches `main` — squashing
is done by hand, on purpose.

**`gh-pages` holds the web page and the sound files.** Every run builds this
branch again from nothing, as a brand new repository with a single commit, and
force-pushes it. So that branch always holds exactly one commit and only the 7
days the page shows.

The reason is size. Git normally remembers every version of every file for ever.
One mp3 a day would be about 1 GB after a year, even though the page only ever
shows a week. Rebuilding the branch from nothing means it can never grow. Iker
chose this on 2026-09-16.

Two guards in `pipeline/publish.py` protect that decision. The push is refused if
the branch name looks like a code branch (`main`, `master`, `develop`, ...), and
refused if the folder being published has no `index.html` in it. Both guards have
their own checks in `selftest.py`. So the daily run can never touch `main`.

**Old days are never deleted from this box.** They only stop being published.
`out/days/` keeps every day for ever.

## Commands

Run these in `~/devida`.

| Command | What it does |
|---|---|
| `python3 selftest.py` | 206 quick checks. No internet, no keys, no voice. |
| `./setup.sh` | Installs what the code needs. Safe to run again. |
| `./run.sh --skip-voice` | Reads the news and writes the content. No sound, no publishing. |
| `./run.sh --dry-run` | Builds everything including sound, publishes nothing. |
| `./run.sh` | The real daily run. Builds and publishes. |
| `./run.sh --publish-only` | Rebuilds the page from days already on this box. |
| add `--force` | Build the day again from scratch. |
| add `--date 2026-09-15` | Work on another day. |
| add `--stories 5` | Use fewer stories, for a quick test. |

## Settings

Everything has a safe default, so no settings file is needed. To change
something, put it in `~/alpha/.env` on the box.

| Setting | Default | What it is |
|---|---|---|
| `STORY_COUNT` | 15 | The **most** stories one day may have. It is a ceiling, not a target. A real day is usually 5 to 8, because most stories are dropped. |
| `SUMMARY_WORDS` | 130 | Roughly how long each description is. Simple English needs more words. **Iker read a full day at this setting on 2026-09-16 and said to leave it. Do not shorten it.** |
| `PAGE_DAYS` | 7 | How many days the page shows. |
| `TTS_VOICE` | `en-US-AriaNeural` | Which Microsoft voice reads the news. |
| `TTS_RATE` | `-10%` | Speed of the voice. Negative is slower. |
| `SITE_BRANCH` | `gh-pages` | The branch the page is pushed to. |

## The daily job

The timer runs at 03:00 Vietnam time, and again at 04:00 if the first run failed.
The second run reuses the content the first run already wrote, so it is cheap.

```
mkdir -p ~/.config/systemd/user
cp ~/devida/devida.service ~/devida/devida.timer ~/.config/systemd/user/
systemctl --user daemon-reload
systemctl --user enable --now devida.timer
systemctl --user list-timers devida.timer
```

Every run writes `out/last-run.txt`. It is always exactly one line: `OK ...` or
`FAIL ...`. The full log of a day is in `out/days/<date>/run.log`.

## Things that already cost time

1. **The box clock is UTC**, 7 hours behind Vietnam. The timer file names the
   Vietnam time zone itself. Do not change it to UTC hours.
2. **The `claude` command is not found when the timer starts the run**, because
   the timer does not load the normal login settings. `run.sh` fixes this by
   adding `~/.local/bin` to the path. Do not remove that line.
3. **edge-tts can break without warning.** Microsoft does not promise this
   service to anyone. On 2026-09-16 version 7.0.2 started getting HTTP 403 and
   the fix was to install a newer version. If the sound stops working, try
   upgrading edge-tts first.
4. **A Python error is long, and only its last line says anything useful.** The
   voice code keeps the last line on purpose. Do not "fix" it back to the first.
5. **The sound file carries a stamp of the exact words it says.** Before the page
   publishes a sound it checks that stamp against the text it is about to print.
   If they disagree the sound is left off. This exists because on 2026-09-16 a
   page went out showing 15 stories and playing a leftover recording of 3.
6. **`main` is always one commit, and force-pushing it is allowed.** Iker gave
   standing permission on 2026-09-16 and confirmed it. Keep it that way. Because
   there is no history to fall back on, run `selftest.py` before every push, and
   never squash away work that exists nowhere else.
7. **A full day is about 22 minutes of sound, and that is on purpose.** Claude
   writes roughly 170 words a story, more than the 130 asked for, because the
   prompt says longer is better for simple English. Iker read and heard a full
   day at this setting on 2026-09-16 and said "Leave it. I like the current
   english". Do not shorten the descriptions, cut the story count, or speed the
   voice up to make the recording shorter. If it ever needs changing, Iker will
   say so.
8. **GitHub Pages takes a minute or two to rebuild after a push.** Checking the
   live address straight away can show the old page and look like a bug. To see
   what was really pushed, read the branch itself:
   `raw.githubusercontent.com/programever/devida/gh-pages/index.html`.
