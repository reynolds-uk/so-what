# Example: a price rise deck

A made-up deck proposing a price rise, and what So What? did with it. Everything in the deck is invented. This one shows the parts of the job that aren't cutting: two merges, a split, a new order, and vague lines replaced by the facts the deck already had.

- [before.pptx](before.pptx) is the deck as it started: 11 slides.
- [after.pptx](after.pptx) is the deck So What? handed back: 7 slides.

This is one run, on the 1st of January 2027, by Claude Sonnet, with version 1.1.0 of the instructions. It had seen nothing but [SO-WHAT.md](../../SO-WHAT.md) and the deck. What it said is copied below as it said it. The only edits are file paths.

![The 11 slides before](before.png)

![The 7 slides after](after.png)

*Recorded with version 1.1. Since version 1.2 you get the fixed deck first and the questions after it.*

## 1. It was asked

> Use the instructions in SO-WHAT.md on the deck pricing.pptx.

## 2. It read the deck and stopped

> I've read the deck and haven't changed it yet. Of the 10 content slides, 6 have facts but no clear point, 1 makes claims it doesn't back up and 3 should be cut. The decision you're asking for is on slide 9, near the end.
>
> | Slide | Title now | Answer | What I found |
> |---|---|---|---|
> | 2 | Our pricing journey | Cut | History the decision doesn't need |
> | 3 | Rollout plan | So what? | Price list 14 March, emails 21 March, new price 1 April |
> | 4 | Test results | So what? | Conversion fell from 51.7% to 49.2% at £108. Two points |
> | 5 | Revenue impact | So what? | At £108, test revenue was £127,440 against £119,040. Merge with 4 |
> | 6 | Why customers stay | Says who? | Only retention has support: same point as slide 7 |
> | 7 | Renewals | So what? | Renewals rose from 86% in 2025 to 88% in 2026 |
> | 8 | Risks | So what? | £108 is untested on existing customers. Two points |
> | 9 | Recommendation and next steps | So what? | Raise the annual plan to £108 for new customers from 1 April |
> | 10 | Key takeaways | Cut | Recap with nothing behind it |
> | 11 | Questions? / Thank you | Cut | Closing slide with no content |
>
> **The three things the room will ask**
> - What do you need from us? Answered on slide 9.
> - Who does it, and by when? Not answered. Slide 3 names teams and two dates but no people, and the 1 April go-live has no owner.
> - What would make you stop? Not answered.
>
> I found no numbers that disagree.
>
> **What I'd do**
> - Move the decision to the slide after the title, with the test result and the competitor prices from slide 8 (£120 and £132) behind it.
> - Merge 4 with 5, and 6 with 7. Split the rising support cost on slide 4 into its own slide. Cut 2, 10 and 11.
> - The new order would be title, decision, test, renewals, support cost, risks, rollout plan: 7 slides instead of 11.
>
> **Two questions before I fix it**
> 1. Who is the named person for each of these: the price list (14 March), the customer email (21 March) and the new price going live (1 April)?
> 2. What would make you stop or change the £108 decision?
>
> **Still open** (answer any of these if you can; you don't have to)
> - Slide 6 says customers see strong value, are loyal and engaged, and give great feedback. Nothing in the deck shows this, so those lines will come off unless you have evidence.
> - Slide 8 says some customers may react badly, but doesn't say which customers or why you expect it.
> - The new price is for new customers only, so what will the 21 March email tell existing customers?
> - The test measures first purchases. Do you know whether people who buy at £108 will renew at the same rate as those on £96?
>
> Reply with what you can, or say "go ahead" and I'll fix a copy using only what's in the deck, leaving your original as it is.

## 3. The deck's owner answered

> 1. Dana Okafor in Finance updates the price list by 14 March and owns the 1 April launch. Sam Reid in the customer team sends the email by 21 March.
> 2. We go back to £96 if fewer than 45% of new visitors buy the annual plan in April.
>
> On the open list: I have nothing on customer value beyond the renewal figures. I can't say which customers would react badly, it's a general worry. The email tells existing customers their price stays at £96. We don't know yet whether people who buy at £108 renew at the same rate.
>
> Go ahead and fix it.

## 4. It fixed the deck and reported

> I've fixed a copy of your deck: `pricing-so-what.pptx`. Your original is unchanged. I checked the layout in LibreOffice, so flip through it once in PowerPoint.
>
> **Check this before you present.** Your stop line may be set too low. If April comes in only just above 45%, £108 would bring in less per visitor than £96 did in the test, and you would still keep the higher price. Consider raising the threshold. I've put your figure on the slide as you gave it.
>
> **What changed**
>
> **Slides:** 11 before, 7 now. The new order is title, decision, test, renewals, support cost, risks, plan.
>
> **Cut**
> - "Our pricing journey", including the 2023 team accounts and 2025 brand refresh
> - "Key takeaways"
> - "Questions? / Thank you"
>
> **Merged, split and moved**
> - "Test results" and "Revenue impact" are now one slide with a side-by-side table.
> - "Why customers stay" is folded into "Renewals", which already had the retention figures.
> - The support tickets and cost lines from "Test results" have their own slide.
> - "Recommendation and next steps" is now the decision slide, straight after the title.
> - "Rollout plan" is now last, as a table in date order with owners.
>
> **Headlines**
>
> | Old | New |
> |---|---|
> | Recommendation and next steps | Raise the annual plan to £108 for new customers from 1 April |
> | Test results / Revenue impact | At £108, conversion was 49.2% and revenue £127,440 |
> | Renewals | The renewal rate rose from 86% in 2025 to 88% in 2026 |
> | (new slide) | Support and hosting per annual customer rose from £31 to £44 |
> | Risks | We don't yet know if £108 buyers will renew as often |
> | Rollout plan | Price list by 14 March, email by 21 March, launch 1 April |
>
> **Body text**
>
> | Old | New |
> |---|---|
> | Two revenue lines | "Test revenue from 2,400 visitors: £127,440 at £108, £119,040 at £96" on the decision slide, and in the test table |
> | Competitor prices, listed under Risks | Same line, moved to the decision slide |
> | Test result sentences | Table rows, with "6-week test, new visitors only." underneath |
> | Support sentences | Table comparing 2024 with the latest figures |
> | "Retention is excellent" | Replaced by the renewal table |
> | "Customers see strong value in the annual plan", "A loyal and engaged customer base", "Great feedback from the community", "Customers love the annual plan" | Removed, nothing backs them |
> | "Pricing is a powerful lever", "We are ready to move forward" | Removed |
> | "Some customers may react badly to a price rise" | Removed, as you described it as a general worry |
> | "Email existing customers" | "Email existing customers that their price stays at £96" |
> | "New price live" | "Launch £108 for new customers" |
>
> **Added from your reply**
> - The stop condition and Dana Okafor as launch owner, on the decision slide.
> - Dana and Sam Reid as owners, on the plan.
> - Existing customers staying at £96, on the risks and plan slides.
> - Not knowing yet how £108 buyers will renew, as the risks headline.
>
> **Limit:** you didn't give one.
>
> **Number check:** there are no new numbers apart from your 45%, and none changed. The only one gone is 2023, from the history slide.
>
> **Still open**
> - Whether 45% is the right stop line.
> - Who checks the April figure, and when the decision to go back to £96 is made.
> - Whether people who buy at £108 renew at the same rate.
> - Customer value has no evidence beyond the renewal figures.
> - The worry about customers reacting badly is no longer on the risks slide. If you want the room to discuss it, add the line back.
>
> So What? by David Reynolds, sowhat.valuecreator.io

## What to notice

- Eleven slides became seven, and the deck says more. Every slide that stayed has a headline the room can argue with.
- "Retention is excellent" became the renewal figures. The three lines beside it had nothing behind them, so they came off and it said so.
- One slide was doing two jobs, a test result and a rising cost. Each now has its own slide.
- Five sentences of test figures became one table you can read across.
- It found two things nobody asked about: the stop line may be too low, and the test says nothing about renewals at the new price. It raised both with the owner and wrote neither onto a slide as its own opinion.
- No number changed and none was worked out. You can check: `python3 skills/so-what/scripts/check_numbers.py examples/pricing/before.pptx examples/pricing/after.pptx --allow "45%"`
- The slides are plain. It kept the deck's own template and added no charts or pictures.
