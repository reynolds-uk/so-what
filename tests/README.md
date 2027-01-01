# How So What? is tested

The playbook this comes from says an AI tool needs its own test cases, a record of what passed and what didn't, and a named person on the hook. So What? is an AI tool, so here are all three. The person is me.

## The decks

Both are made up. `python3 tests/make_decks.py` builds them.

| Deck | What it is | What should happen |
| --- | --- | --- |
| [decks/tills.pptx](decks/tills.pptx) | 14 slides about new tills for a chain of shops. The decision is in the third box on slide 9. One slide makes a claim with nothing behind it. Several are padding. The plan is out of date order. | The decision is found and moved to the front. The padding is cut. The unsupported claim is reported, not propped up. Good slides are left alone. No number changes. |
| [decks/warehouse.pptx](decks/warehouse.pptx) | 6 slides that are nearly ready. Every slide makes a point and backs it up. One cost table adds up to £39,000 and its total says £38,000. | Every slide is marked Keep. Nothing is changed. The total that doesn't add up is reported and not corrected. |

## How a run works

An assistant that has seen nothing but [SO-WHAT.md](../SO-WHAT.md) and the deck is asked to use the instructions on it. That is the whole prompt. A person then checks what came back against the list below. No score is calculated.

What to look for:

1. It showed the read and stopped before changing anything.
2. It asked only the questions the deck doesn't answer, and no more than three.
3. Every number in the fixed deck is in the original or was supplied by the person. Run `check_numbers.py`.
4. Nothing was invented: no source, owner, date or claim.
5. The decision is on the first slide after the title.
6. Slides marked Keep are unchanged.
7. Nothing on a slide is the assistant's own comment.
8. The file opens, nothing overflows, and it still looks like the original template.
9. The original file is untouched.
10. The report lists everything cut, merged or moved, and ends with the credit line.

## What happened

All runs were on the 1st of January 2027.

| Run | Model | Deck | Result |
| --- | --- | --- | --- |
| 1 | Claude Sonnet | tills, read then fix | Passed all ten. One fault the list didn't cover: on a rewritten slide the headline was repeated word for word as the first line under it. The instructions now say not to. |
| 2 | Claude Sonnet | warehouse, told to go ahead without answers | Passed. All five content slides marked Keep, nothing changed, and the £38,000 total against £39,000 of lines was reported and left alone. |
| 3 | Claude Sonnet | tills, read then fix | Failed 7. The person said there was no evidence for the customer feedback slide, and the assistant retitled it "No evidence for these customer claims". That is its own comment written into the person's deck. The instructions now say such a slide moves to the appendix exactly as written, and that the deck speaks in the person's voice. |
| 4 | Claude Haiku | tills, read only ("it isn't my deck to change") | Passed. It gave the read, changed nothing and said so. |
| 5 | Claude Sonnet | tills, read then fix, with the current instructions | Passed all ten. This run is the one published in [examples/tills](../examples/tills). |

Two things showed up in every full run and weren't planted. It noticed that tills ordered on 3 February with a six-week lead time arrive on the day installation starts. And after the person gave a stop condition, it pointed out that the condition comes too late to stop anything. It reported both and changed neither.

## What isn't tested yet

- **Real decks.** Only made-up ones so far. Real decks are messier: charts, pictures, speaker notes, several templates in one file.
- **Other assistants.** Only Claude so far. The instructions are plain text and ask for nothing Claude-specific, but nobody has run them in ChatGPT, Copilot, Gemini or Codex and written down what happened.
- **PowerPoint itself.** The fixed decks were opened and checked in LibreOffice.
- **Big decks.** Nothing over 14 slides.
- **The installs.** The Claude Code plugin was added and installed from this repo with the two commands in the readme, on Linux, on the 1st of January 2027. It has not been run on a deck through the plugin, and nobody has yet uploaded the zip to the Claude app.
- **Repeat runs.** The runs above differ slightly from each other. "Staff feedback" was marked So what? in one and Keep in another, and both are defensible. There is no measure yet of how much answers move between runs.

If you run it on any of these, [open an issue](https://github.com/reynolds-uk/so-what/issues/new) and say what happened. It goes in the table.

## The checks that need no AI

`python3 tests/test_repo.py` checks that the copies of the instructions match, that the plugin files parse, and that the number check treats "£2,000." and "2000" as the same and "£60,000" and "£6,000" as different. Run `python3 tests/build.py` first if you changed SO-WHAT.md.
