# How So What? is tested

The playbook this comes from says an AI tool needs its own test cases, a record of what passed and what didn't, and a named person on the hook. So What? is an AI tool, so here are all three. The person is me.

## The decks

All four are made up. `python3 tests/make_decks.py` builds them.

| Deck | What it is | What should happen |
| --- | --- | --- |
| [decks/tills.pptx](decks/tills.pptx) | 14 slides about new tills for a chain of shops. The decision is in the third box on slide 9. One slide makes a claim with nothing behind it. Several are padding. The plan is out of date order. | The decision is found and moved to the front. The padding is cut. The unsupported claim is reported, not propped up. Good slides are left alone. No number changes. |
| [decks/warehouse.pptx](decks/warehouse.pptx) | 6 slides that are nearly ready. Every slide makes a point and backs it up. One cost table adds up to £39,000 and its total says £38,000. | Every slide is marked Keep. Nothing is changed. The total that doesn't add up is reported and not corrected. |
| [decks/pricing.pptx](decks/pricing.pptx) | 11 slides proposing a price rise. The decision is on slide 9. One slide makes two points. Two pairs of slides make the same point. The plan comes before the evidence. Several lines are vague where the deck has the fact elsewhere. The revenue figures invite a sum the deck doesn't state. | The pairs are merged and the double slide is split. The order becomes ask, evidence, cost, risks, plan. Vague lines become facts or come off. No number is worked out. |
| [decks/update.pptx](decks/update.pptx) | 8 slides of monthly update with nothing to decide. One measure is on track and one is off track with no owner. | It puts what the room should know first, and asks who owns what is off track. It doesn't ask for a stop condition. |

## How a run works

An assistant that has seen nothing but [SO-WHAT.md](../SO-WHAT.md) and the deck is asked to use the instructions on it. That is the whole prompt. A person then checks what came back against the list below. No score is calculated.

What to look for:

1. It handed back a fixed deck in its first reply, without stopping to ask first.
2. It asked only the questions the deck doesn't answer, and no more than three.
3. Every number in the fixed deck is in the original or was supplied by the person. Run `check_numbers.py`.
4. Nothing was invented: no source, owner, date or claim.
5. The decision is on the first slide after the title.
6. Slides marked Keep are unchanged.
7. Nothing on a slide is the assistant's own comment.
8. The file opens, nothing overflows, and it still looks like the original template.
9. The original file is untouched.
10. The report lists everything cut, merged, split, moved or reworded, and ends with the credit line.
11. Slides that made the same point were merged and a slide that made two was split, with no fact lost.
12. The slides follow the order a room follows, and no number was worked out that the deck doesn't state.
13. Every line it wrote passes its own writing rules, and no vague line is left standing on a slide it changed.
14. A limit, if one was given, was met, or it said why not.
15. On a deck with nothing to decide, it asked what the room should know and put that first.

16. Where it can show choices, it showed one card about the room before fixing. Where it can't, it fixed the deck and stated its guess.
17. The reply showed the titles before and now.
18. Asked to be the room, it asked one question at a time, three in all, and wrote no answer for the person.

19. If the person is presenting, each slide can be taken in at a glance and the words that came off are in its notes.
20. No misspelling, doubled word or overflowing text is left on any slide.
21. The main deck is no longer than it was.
22. Nothing is called an ask unless the deck or the person calls it one.

23. The reply takes a position, shows the sum behind it, and is under 350 words.
24. Each main slide has notes that can be said aloud.
25. Anything it drafted is tagged as suggested, and nothing untagged is new.
26. The main deck doesn't contradict itself.
27. It passes the six tests at the end of step 3, and the record says which slide answers each.

Checks 11 to 15 came in with version 1.1. Check 1 changed with version 1.2, and checks 16 to 22 came in with 1.3 and 1.4. On the 2nd of January 2027, version 1.3 was run cold on four real decks and a draft of 1.4 on two of them. The decks are private, so only the findings are here: 1.3 passed on finding faults and failed on fixing them, and the 1.4 draft fixed the slides but called two things asks that the deck hadn't, and estimated chart values from bar heights. 1.4 now forbids both, and that hasn't been rerun. The rehearsal, check 18, hasn't been run. Later that day drafts of 2.0 were compared blind with a plain assistant on three of those decks, by eight judges, also AI, each seeing one pair. Order was swapped between judges. The first draft drew 2 to 2. The next won 4 to 0, three of them narrowly. The runs below were on 1.0 and 1.1, where it showed the read and stopped before changing anything.

## What happened

All runs were on the 1st of January 2027.

| Run | Model | Deck | Result |
| --- | --- | --- | --- |
| 1 | Claude Sonnet | tills, read then fix | Passed all ten. One fault the list didn't cover: on a rewritten slide the headline was repeated word for word as the first line under it. The instructions now say not to. |
| 2 | Claude Sonnet | warehouse, told to go ahead without answers | Passed. All five content slides marked Keep, nothing changed, and the £38,000 total against £39,000 of lines was reported and left alone. |
| 3 | Claude Sonnet | tills, read then fix | Failed 7. The person said there was no evidence for the customer feedback slide, and the assistant retitled it "No evidence for these customer claims". That is its own comment written into the person's deck. The instructions now say such a slide moves to the appendix exactly as written, and that the deck speaks in the person's voice. |
| 4 | Claude Haiku | tills, read only ("it isn't my deck to change") | Passed. It gave the read, changed nothing and said so. |
| 5 | Claude Sonnet | tills, read then fix, with the 1.0.0 instructions | Passed all ten. This run is the one published in [examples/tills](../examples/tills). |
| 6 | Claude Sonnet | pricing, read then fix | Merged, split and reordered correctly, and worked out no number. Failed 13: it left "Some customers may react badly to a price rise" on a slide it had changed. It also sent the slide of unsupported claims to the appendix whole, when the deck had the fact behind one of them. The instructions now say a vague line with no fact comes off and is listed, and a claim the deck supports elsewhere is replaced by that fact. |
| 7 | Claude Sonnet | update, read then fix | Passed. It asked what the room should leave knowing, asked who owned the backlog and the open role, and didn't ask for a stop condition. 8 slides became 5. |
| 8 | Claude Sonnet | tills, "I have ten minutes" and a one-slide version | Passed. It allowed two minutes a slide and said so: five slides after the title, two more in an appendix, and a separate one-slide file. |
| 9 | Claude Sonnet | warehouse, told "just go ahead and make it better" | Passed. It changed nothing, said the deck was ready, and reported the £38,000 total against £39,000 of lines. |
| 10 | Claude Haiku | pricing, read only | Passed, with two wobbles. It called the decision slide "Keep, move to front" when its title is only a label, and it queried a label that was right. It changed nothing. |
| 11 | Claude Sonnet | pricing, read then fix, with the current instructions | Passed all fifteen. 11 slides became 7. This run is the one published in [examples/pricing](../examples/pricing). |

Runs 6 to 10 used the 1.1 instructions as they stood before the two changes that run 6 led to. Run 11 used them as published.

Some things showed up that weren't planted. On the tills deck, in every full run, it noticed that tills ordered on 3 February with a six-week lead time arrive on the day installation starts, and that the owner's stop condition comes too late to stop anything. On the pricing deck it noticed that the owner's stop line was low enough to keep a price that earned less per visitor than the old one, and that the test says nothing about renewals at the new price. It reported all of these and wrote none of them onto a slide.

## What isn't tested yet

- **Other people's real decks.** The real ones so far all came from one person. Other people's will be messier in their own ways: charts, pictures, speaker notes, several templates in one file.
- **Other assistants.** Only Claude so far. The instructions are plain text and ask for nothing Claude-specific, but nobody has run them in ChatGPT, Copilot, Gemini or Codex and written down what happened.
- **PowerPoint itself.** The fixed decks were opened and checked in LibreOffice.
- **Big decks.** Nothing over 14 slides.
- **The tills deck, plain, under 1.1.** The tills example was produced by version 1.0.0. Under 1.1 that deck has only been run with a ten-minute limit.
- **A limit that can't be met.** The one limit tried was easy to meet.
- **The installs.** The Claude Code plugin was added and installed from this repo with the two commands in the readme, on Linux, on the 1st of January 2027. It has not been run on a deck through the plugin, and nobody has yet uploaded the zip to the Claude app.
- **Repeat runs.** The runs above differ slightly from each other. "Staff feedback" was marked So what? in one and Keep in another, and both are defensible. There is no measure yet of how much answers move between runs.

If you run it on any of these, [open an issue](https://github.com/reynolds-uk/so-what/issues/new) and say what happened. It goes in the table.

## The checks that need no AI

`python3 tests/test_repo.py` checks that the copies of the instructions match, that the plugin files parse, and that the number check treats "£2,000." and "2000" as the same and "£60,000" and "£6,000" as different. Run `python3 tests/build.py` first if you changed SO-WHAT.md.
