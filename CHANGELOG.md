# Changes

## 2.1.0, 2nd January 2027

Six tests the deck has to pass before you get it. They come from the first run in ChatGPT, which thought well and handed back slides with no charts.

- The most important numbers are shown as a chart.
- Your best proof is on a slide, and never only in the notes.
- The opening makes a claim.
- The close asks for something.
- The upside sits beside the risk.
- The answer it suggests agrees with the slides.

It also asks whether each gain is before or after the cost of getting it. The citation file is fixed: recent versions had the wrong numbers in it.

## 2.0.0, 2nd January 2027

It thinks about your case as well as your slides.

- It tells you straight what it thinks: what your case is, where it's weakest and the one change that would do most.
- It works your numbers, finds the assumption that matters most and shows what happens if it comes in at half.
- It attacks your case the way a sceptic in the room would, and gives you the best answer you have.
- Speaker notes you can say aloud, with likely questions and answers.
- It drafts what's missing, such as the ask, and labels it as suggested.
- Claims nothing backs come off the headlines.
- The reply is under 350 words. The full record goes in a file.
- Tested blind against a plain assistant. See the README.

## 1.4.0, 2nd January 2027

Bolder on the slides. It was run on four real decks, and 1.3 found the problems and left too many slides as they were.

- It asks whether you're presenting the deck or sending it. A presented slide is cut down to what a room can take in, and the words that come off go into its speaker notes.
- It fixes misspellings, doubled words and text outside its box on every slide.
- The main deck never ends up longer than it started.
- It keeps the lines that sound like you.
- It compares each changed slide with the original and redoes any that got worse.
- A PDF comes back as a PowerPoint with text you can edit.
- It opens with the cost only when you're asking for money, and never turns something the deck mentions into an ask.

## 1.3.0, 2nd January 2027

It now works for the people you're presenting to, and gets you ready for them.

- You confirm who's in the room, what you want from them and how long you have. With buttons where your assistant has them, and a stated guess where it doesn't.
- The reply shows your titles before and now, so you can read the new argument at a glance.
- It ends on the first thing the room is likely to ask.
- Say "be the room" to rehearse the three hardest questions, one at a time.

## 1.2.0, 2nd January 2027

You now get your deck in the first reply.

- It no longer stops after reading to ask questions. It fixes the deck, hands it back, then asks.
- Three questions at most in total. Anything else is listed as still open.
- The reply is shorter at the top: the deck, what to check before you present, the questions, then the list of changes.
- A PDF comes back as rebuilt slides. It no longer asks for the original.
- A claim with nothing behind it stays where it is until you say you can't back it.

## 1.1.0, 1st January 2027

It now makes a deck better as well as shorter.

- Vague lines are replaced by the facts they were pointing at, when the deck has them. A vague line with no fact behind it comes off and is listed.
- Slides that make the same point are merged. A slide that makes two points is split.
- The slides are put in the order a room follows: the ask, the evidence, the cost, the risks, the plan.
- Decks with nothing to decide, such as a monthly update: it asks what the room should leave knowing and puts that first.
- A length limit, in slides or minutes.
- A one-slide version, on request.
- Rules for how it writes, and a check of its own lines against them before it hands anything back.
- It lists the questions a sharp person in the room would ask and the deck can't answer.
- It no longer works out numbers the deck doesn't state.
- Two new test decks and six more recorded runs. A second worked example, [examples/pricing](examples/pricing).

## 1.0.0, 1st January 2027

First version.

- The instructions: read, ask, fix, check, report, with five rules that don't bend.
- The So What grid: Keep, So what?, Says who?, Cut.
- The three questions: what do you need from the room, who answers for it and by when, what would make you stop.
- A script that checks a fixed deck contains no number the original didn't.
- A worked example on a made-up deck, and a record of every test run, including the two that found faults.
