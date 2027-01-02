# So What?

**Find the point of every slide before the room has to.**

![Before: a slide titled Store rollout update, with the decision hidden in the third of three boxes. After: the slide So What? put first, titled Approve £60,000 for 30 more stores.](docs/img/readme-hero.png)

So What? is a plain set of instructions for an AI assistant. Give it a deck you drafted with AI. It reads the deck the way the people you're presenting to will, and hands back a better deck: the point first, every line specific, nothing there without a reason. Then it plays the room and asks what they will. By David Reynolds. The site is [sowhat.valuecreator.io](https://sowhat.valuecreator.io).

It's free. There's no app and no account. Your deck goes to the assistant you already use and nowhere else.

## Use it

Give your assistant the deck and say:

```text
Read sowhat.valuecreator.io/so-what.md and use it on this deck
```

If your assistant can't open links, open [SO-WHAT.md](SO-WHAT.md), copy all of it, and paste it in with your deck.

To have it always there, [install it](#install-it).

## What it does

1. **It reads every slide and finds its point.** Every slide gets one of four answers. Where your assistant can show buttons, you tap to confirm who's in the room, what you want from them and whether you're presenting the deck or sending it.
2. **It tells you what it really thinks.** What your case is, where it's weakest, the sum that shows it, and the one change that would do most for it. In under 350 words.
3. **It hands back a better deck, with notes you can speak from.** Each slide's notes have what to say, the questions it will draw and how to answer them. Your original is untouched and every change is listed in a file.
4. **Then it plays the room.** It tells you the first thing they're likely to ask. Say "be the room" and it puts the hardest three to you, one at a time, and tells you whether each answer would satisfy them.

What "better" means:

- The decision goes first.
- Your best idea moves to the front, wherever it was hiding.
- The money is stated plainly when your case depends on it.
- Objections your deck raises get answered.
- Backup slides are named by the question they answer.
- Crowded slides are cut to what a room can take in. The words that come off are kept in a file.
- Typos, doubled words and text outside its box are fixed.
- Every headline states its point, using the slide's own numbers.
- A vague line is replaced by the fact it was pointing at, when your deck has that fact somewhere.
- Slides that make the same point are merged. A slide that makes two is split.
- The slides go in the order a room follows: what you're asking, the evidence, the cost, what could go wrong, who does what by when.
- Numbers compared in sentences are set side by side in a table.
- Your answers to its questions go in where they belong.
- A PDF comes back as rebuilt slides that follow its look.
- Slides with no reason to be there are cut or moved to an appendix.

Everything on a slide comes from your deck or from you, with one exception. If your deck is missing something it needs, such as the ask, it drafts it and labels it **Suggested: keep or delete**. The label shows when you edit and not when you present.

![Fourteen slides of a made-up deck, each marked with the answer it got. Six are struck through as cut.](docs/img/readme-deck.png)

### The four answers

| | Something behind it | Nothing behind it |
| --- | --- | --- |
| **Makes a point** | **Keep.** It is left alone. | **Says who?** A claim with nothing behind it. |
| **No point yet** | **So what?** The facts are there and nobody has said what they add up to. | **Cut.** No point and nothing behind it. |

This is the So What grid. It's free to reuse with a credit. There is [a picture of it](docs/img/grid.png) you can use.

### You can also ask for

- **A rehearsal.** Say "be the room", at any point.
- **A length.** "I have ten minutes" or "get this to five slides". It cuts and merges first, then moves what the room needs least to an appendix. It won't drop the ask, the cost or the stop condition to hit a number.
- **One slide.** The whole deck on a single slide, saved as a separate file.
- **An update with nothing to decide.** It asks what the room should leave knowing, and puts that first.
- **Only the read.** For a deck someone sent you. It tells you what the deck says and changes nothing. Say it isn't your deck, or ask what's wrong with it.

### How it writes

A tool that tidies AI writing shouldn't add more of it. These rules are in the instructions, and it checks its own lines against them before it hands anything back.

- It says things the way you would say them to the room, in your words for things.
- It puts a fact in place of an adjective. If your deck has no fact to put there, the line comes off and it tells you.
- One idea to a line, and shorter than what it replaces.
- The any-deck test: a line that could sit unchanged in another company's deck says nothing, so it is made specific or cut.

It won't write words that sell and don't say (seamless, robust, transformative, leverage), three things in a row because three sounds complete, a headline with a colon and a slogan, a question as a headline, or a slide called Key takeaways.

### What it won't do

- Write a deck from nothing.
- Invent a point, a number, a name, a date or a source.
- Change a number, put a sum of its own on a slide without labelling it, or delete a slide without showing you.
- Add charts, pictures, icons or colours, or redesign your template.
- Touch a slide that already works.
- Give you a score or hide that you used AI.

## Two examples

Each has a made-up deck, the deck So What? handed back, and everything it said along the way. Nothing was edited afterwards. They were recorded with version 1.1, which asked its questions before it changed anything.

[examples/tills](examples/tills) is about finding the point. The decision was in the third box on slide 9. It moved to slide 2. Fourteen slides became nine. No number changed. It also noticed something nobody had asked about: the condition for stopping the rollout came too late to stop anything.

[examples/pricing](examples/pricing) is about making what stays better. Eleven slides became seven. Two pairs of slides were merged and one slide was split. "Retention is excellent" became the renewal figures the deck already had. Five sentences of test results became one table. It also pointed out that the owner's stop line was low enough to keep a price that earned less.

| Before | After |
| --- | --- |
| Recommendation and next steps | Raise the annual plan to £108 for new customers from 1 April |
| Test results, and Revenue impact | At £108, conversion was 49.2% and revenue £127,440 |
| Why customers stay, and Renewals | The renewal rate rose from 86% in 2025 to 88% in 2026 |
| Rollout plan | Price list by 14 March, email by 21 March, launch 1 April |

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
| [examples](examples) | Two made-up decks, before and after, with the full exchange. |
| [tests](tests) | The made-up decks it is tested on, what passed, what failed and what isn't tested yet. |
| [docs](docs) | The website. |

## How it was tested

It was run cold: an assistant that had seen nothing but the instructions and a deck. On the 1st of January 2027 it was run eleven times on four made-up decks, in two Claude models. Two decks have the faults it is meant to find. One is a monthly update with nothing to decide. One is nearly ready, with a total that doesn't add up. On that one it changed nothing and reported the total. Three of the eleven runs found a fault in the instructions, and each fault was fixed.

On the 2nd of January it was tested against a plain assistant: the same deck, no instructions, asked to make it the best it could be. Judges who didn't know which was which compared the two. They were AI judges as well, told to be tough and to check every sum.

| | Decks | Result |
| --- | --- | --- |
| First try | Two private decks | A draw, 2 to 2. So What? had the better thinking and the plain assistant had the more finished deck. |
| Second try, after fixing that | One of those and a new one | So What? won all 4, one clearly and three narrowly. |

Version 2.0 also fixes what the second set of judges raised. That's a small test on one person's decks, and the rehearsal hasn't been tested yet.

It has been run once in ChatGPT, on version 2.0. The thinking was good and the slides had no charts. Version 2.1 adds six tests to fix that, and hasn't had a run yet. It has not been run on enough real decks. [tests/README.md](tests/README.md) has the detail, including what went wrong along the way. If it gets something wrong on your deck, [tell me](https://github.com/reynolds-uk/so-what/issues/new) and it becomes a test.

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

If you use it on something real, I'd like to hear how it went. [CONTRIBUTING.md](CONTRIBUTING.md) says how to help, and [these are good places to start](https://github.com/reynolds-uk/so-what/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22).

To hear when a new version is out, press **Watch** at the top of this page on GitHub, then **Custom**, then **Releases**.
