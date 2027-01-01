# So What?

**Find the point of every slide before the room has to.**

![Before: a slide titled Store rollout update, with the decision hidden in the third of three boxes. After: the slide So What? put first, titled Approve £60,000 for 30 more stores.](docs/img/readme-hero.png)

So What? is a plain set of instructions for an AI assistant. Give it a deck you drafted with AI. It reads the deck the way the people you're presenting to will, asks you for what it can't work out, and hands your deck back with the point first. By David Reynolds. The site is [sowhat.valuecreator.io](https://sowhat.valuecreator.io).

It's free. There's no app and no account. Your deck goes to the assistant you already use and nowhere else.

## Use it

Give your assistant the deck and say:

```text
Read sowhat.valuecreator.io/so-what.md and use it on this deck
```

If your assistant can't open links, open [SO-WHAT.md](SO-WHAT.md), copy all of it, and paste it in with your deck.

To have it always there, [install it](#install-it).

## What it does

1. **It reads every slide and tells you what it says.** One line per slide. Every slide gets one of four answers.
2. **It asks you for what it can't work out.** Three questions at most: what you need from the room, who answers for it and by when, and what would make you stop. It only asks the ones the deck doesn't answer.
3. **It fixes the deck and shows you every change.** The decision goes first. Headlines state the point. Slides with no reason to be there are cut or moved to an appendix. You get your own file back, in your own template, with the original untouched.

![Fourteen slides of a made-up deck, each marked with the answer it got. Six are struck through as cut.](docs/img/readme-deck.png)

### The four answers

| | Something behind it | Nothing behind it |
| --- | --- | --- |
| **Makes a point** | **Keep.** It is left alone. | **Says who?** A claim with nothing behind it. |
| **No point yet** | **So what?** The facts are there and nobody has said what they add up to. | **Cut.** No point and nothing behind it. |

This is the So What grid. It's free to reuse with a credit. There is [a picture of it](docs/img/grid.png) you can use.

### What it won't do

- Write a deck from nothing.
- Invent a point, a number, a name, a date or a source.
- Change a number, or delete a slide without showing you.
- Touch a slide that already works.
- Give you a score, redesign your brand or hide that you used AI.

## An example

[examples/tills](examples/tills) has a made-up 14-slide deck, the deck So What? handed back, and everything it said along the way. Nothing in it was edited afterwards.

The short version: the decision was in the third box on slide 9. It moved to slide 2. Fourteen slides became nine. No number changed. It also noticed something nobody had asked about: the condition for stopping the rollout came too late to stop anything.

## Install it

You don't have to install anything. The sentence under [Use it](#use-it) is enough. Installing just saves you saying it.

**Claude (the app).** Download [so-what.zip](https://github.com/reynolds-uk/so-what/raw/main/dist/so-what.zip) and upload it as a skill. Then attach a deck and say "so what?".

**Claude Code.**

```bash
claude plugin marketplace add reynolds-uk/so-what
claude plugin install so-what@so-what
```

Then `/so-what` with a deck in the folder.

**Codex and other assistants that use skills.** Copy the folder [skills/so-what](skills/so-what) into your assistant's skills folder, or ask it to install the skill from this repo.

**Anything else.** Paste [SO-WHAT.md](SO-WHAT.md).

## What's in here

| | |
| --- | --- |
| [SO-WHAT.md](SO-WHAT.md) | The instructions. One file, about five minutes to read. Everything else is a copy of it or a test of it. |
| [skills/so-what](skills/so-what) | The same instructions packaged as a skill, with a small script that checks no number changed. |
| [examples/tills](examples/tills) | A made-up deck, before and after, with the full exchange. |
| [tests](tests) | The made-up decks it is tested on, what passed, what failed and what isn't tested yet. |
| [docs](docs) | The website. |

## How it was tested

It was run cold: an assistant that had seen nothing but the instructions and a deck. On the 1st of January 2027 it was run on two made-up decks in two Claude models. One deck has the faults it is meant to find. The other is nearly ready, with one total that doesn't add up. On that one it changed nothing and reported the total.

It has not yet been run on enough real decks, or in assistants other than Claude. [tests/README.md](tests/README.md) has the detail, including what went wrong along the way. If it gets something wrong on your deck, [tell me](https://github.com/reynolds-uk/so-what/issues/new) and it becomes a test.

## Where it comes from

For nearly twenty years I've led digital, product, technology and AI work in private equity-backed businesses, corporates and start-ups. I've presented to boards and investors, and I've sat on the other side of the table deciding. The questions were the same in every room.

So What? runs on the approach I use for everything else. [My AI playbook](https://github.com/reynolds-uk/ai-playbook) uses it to decide where AI goes in a business, and this applies it to a deck.

| How I run things | What it asks a deck |
| --- | --- |
| Say what it's for | So what? |
| Take out what has no reason to be there | Cut |
| Keep what's claimed apart from what's proven | Says who? |
| Put a name and a date on it, and know what would make you stop | The three questions |

## What's mine and what isn't

"So what?" is an old question and I didn't invent it. Consultants have taught point-first headlines for decades, and Barbara Minto's pyramid principle is the best-known version. What I'd claim is the grid, the three questions, and that they come from using them.

## Using it and crediting it

So What? is [CC BY 4.0](LICENSE). Use it, change it and share it, including commercially, as long as you credit me and link back:

> David Reynolds, *So What?*, https://sowhat.valuecreator.io

For a paper or a report, press **Cite this repository** at the top of this page on GitHub and it gives you the reference. Every list of changes it writes ends with the credit, so leave that line in.

The script in [skills/so-what/scripts](skills/so-what/scripts) is [Apache 2.0](skills/so-what/scripts/LICENSE), which suits code better.

If you use it on something real, I'd like to hear how it went. [CONTRIBUTING.md](CONTRIBUTING.md) says how to help.
