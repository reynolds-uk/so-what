#!/usr/bin/env python3
"""Build the made-up decks So What? is tested on.

    python3 tests/make_decks.py

Writes four decks to tests/decks. tills.pptx has the faults So What? is meant
to find. warehouse.pptx is nearly ready and should be left almost alone.
pricing.pptx needs a merge, a split and a new order. update.pptx is a monthly
update with nothing to decide. Everything in them is invented.
"""
import os
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "decks")
NAVY = RGBColor(0x2D, 0x2A, 0x5C)
INK = RGBColor(0x22, 0x24, 0x2A)
BOXES = [
    (RGBColor(0xEE, 0xEA, 0xFB), RGBColor(0x5B, 0x3F, 0xC4)),
    (RGBColor(0xE6, 0xF0, 0xFB), RGBColor(0x1D, 0x5F, 0xBF)),
    (RGBColor(0xF6, 0xE8, 0xF8), RGBColor(0x9B, 0x36, 0xB7)),
]


def new_deck():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    return prs


def title_slide(prs, title, subtitle):
    s = prs.slides.add_slide(prs.slide_layouts[0])
    s.shapes.title.text = title
    s.placeholders[1].text = subtitle
    return s


def set_title(s, text):
    t = s.shapes.title
    t.left, t.top, t.width, t.height = Inches(0.8), Inches(0.5), Inches(11.7), Inches(1.1)
    t.text = text
    p = t.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    p.runs[0].font.size = Pt(40)
    p.runs[0].font.bold = True
    p.runs[0].font.color.rgb = NAVY


def boxes_slide(prs, title, boxes):
    s = prs.slides.add_slide(prs.slide_layouts[5])
    set_title(s, title)
    n = len(boxes)
    width = (11.7 - 0.4 * (n - 1)) / n
    for i, (head, body) in enumerate(boxes):
        fill, ink = BOXES[i % 3]
        b = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8 + i * (width + 0.4)),
                               Inches(2.2), Inches(width), Inches(3.6))
        b.fill.solid()
        b.fill.fore_color.rgb = fill
        b.line.fill.background()
        tf = b.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = head
        r.font.bold, r.font.size, r.font.color.rgb = True, Pt(28), ink
        p2 = tf.add_paragraph()
        p2.alignment = PP_ALIGN.CENTER
        r2 = p2.add_run()
        r2.text = body
        r2.font.size, r2.font.color.rgb = Pt(24), INK
    return s


def bullets_slide(prs, title, lines, lead=None):
    s = prs.slides.add_slide(prs.slide_layouts[1])
    set_title(s, title)
    body = s.placeholders[1]
    body.left, body.top, body.width, body.height = Inches(0.8), Inches(1.9), Inches(11.7), Inches(4.8)
    tf = body.text_frame
    first = True
    if lead:
        tf.paragraphs[0].text = lead
        tf.paragraphs[0].level = 0
        first = False
    for line in lines:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.text = line
        p.level = 0
    for p in tf.paragraphs:
        for r in p.runs:
            r.font.size = Pt(28)
            r.font.color.rgb = INK
    return s


def table_slide(prs, title, header, rows, note=None):
    s = prs.slides.add_slide(prs.slide_layouts[5])
    set_title(s, title)
    shape = s.shapes.add_table(len(rows) + 1, len(header), Inches(0.8), Inches(2.0),
                               Inches(11.7), Inches(0.6 * (len(rows) + 1)))
    table = shape.table
    for c, text in enumerate(header):
        table.cell(0, c).text = text
    for r, row in enumerate(rows, 1):
        for c, text in enumerate(row):
            table.cell(r, c).text = text
    for row in table.rows:
        row.height = Inches(0.6)
        for cell in row.cells:
            for p in cell.text_frame.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(22)
    if note:
        box = s.shapes.add_textbox(Inches(0.8), Inches(2.4 + 0.6 * (len(rows) + 1)), Inches(11.7), Inches(0.8))
        box.text_frame.word_wrap = True
        run = box.text_frame.paragraphs[0].add_run()
        run.text = note
        run.font.size, run.font.color.rgb = Pt(18), INK
    return s


def tills():
    prs = new_deck()
    title_slide(prs, "New tills programme", "Store rollout update for the board")
    bullets_slide(prs, "Agenda", ["Our journey so far", "Pilot overview and results", "Feedback",
                                  "Costs", "Risks and rollout plan", "Key takeaways"])
    boxes_slide(prs, "Our journey so far", [
        ("Discover", "We listened to stores and explored the options."),
        ("Design", "We shaped a solution with our partners."),
        ("Deliver", "We launched a pilot and learned a lot."),
    ])
    boxes_slide(prs, "Executive summary", [
        ("Strong progress", "The programme is on track and gaining momentum."),
        ("Positive feedback", "Stores and customers are responding well."),
        ("Clear next steps", "We are ready to move to the next phase."),
    ])
    boxes_slide(prs, "Pilot overview", [
        ("Stores", "12 stores across 3 regions took part."),
        ("Duration", "The pilot ran for 8 weeks."),
        ("Scope", "All tills in each pilot store were replaced."),
    ])
    table_slide(prs, "Queues fell in all 12 pilot stores",
                ["Measure", "Before pilot", "During pilot"],
                [["Average queue time at peak", "4.5 minutes", "3.1 minutes"],
                 ["Stores where queue time fell", "", "12 of 12"],
                 ["Transactions measured", "41,200", "43,900"]],
                note="Source: till data for the 8 weeks before the pilot and the 8 weeks of the pilot, all 12 stores.")
    bullets_slide(prs, "Customer feedback", ["Faster checkout experience", "Easier to use",
                                             "A more modern feel in store"],
                  lead="Customers love the new tills")
    bullets_slide(prs, "Staff feedback", [
        "9 of 12 store managers asked to keep the new tills after the pilot",
        "Training took 2 hours per person",
        "3 managers reported problems with the receipt printer in week 1",
    ])
    boxes_slide(prs, "Store rollout update", [
        ("Pilot", "12 stores tested the new tills."),
        ("Cost per store", "£2,000"),
        ("Decision needed", "Approve £60,000 for 30 more stores."),
    ])
    boxes_slide(prs, "Key benefits", [
        ("Efficiency", "Streamlined operations across the estate."),
        ("Experience", "A seamless journey for every customer."),
        ("Insight", "Unlocking the power of our data."),
    ])
    bullets_slide(prs, "Risks and mitigations", [
        "The supplier needs 6 weeks from order to delivery",
        "2 of the 30 stores have old wiring that must be replaced before the tills go in",
        "The receipt printer fault from week 1 of the pilot has a fix, which the supplier has tested in 4 stores",
    ])
    boxes_slide(prs, "Rollout plan", [
        ("Train store staff", "Jo, 14 March"),
        ("Order 30 sets of tills", "Priya, 3 February"),
        ("Install in 30 stores", "Omar, 17 to 28 March"),
    ])
    boxes_slide(prs, "Key takeaways", [
        ("Progress", "The pilot was a success."),
        ("People", "Stores and customers are on board."),
        ("Path", "We have a clear way forward."),
    ])
    title_slide(prs, "Thank you", "Any questions?")
    prs.save(os.path.join(OUT, "tills.pptx"))


def warehouse():
    prs = new_deck()
    title_slide(prs, "Second warehouse shift", "Decision paper for the leadership team")
    bullets_slide(prs, "Approve a second shift at the Leeds warehouse from 1 June", [
        "Orders waited 2.4 days to ship in March, against a promise of 1 day",
        "A second shift of 14 people clears the backlog and costs £38,000 a month",
        "Amara Okafor runs it and reports weekly. We stop if shipping time is still over 1 day on 31 July",
    ])
    table_slide(prs, "Shipping time has more than doubled since January",
                ["Month", "Orders", "Average days to ship"],
                [["January", "18,400", "1.1"], ["February", "21,900", "1.7"], ["March", "25,300", "2.4"]],
                note="Source: warehouse system, all orders shipped from Leeds.")
    table_slide(prs, "The second shift costs £38,000 a month",
                ["Cost", "Per month"],
                [["Wages, 14 people", "£31,000"], ["Supervisor", "£4,500"], ["Energy and equipment", "£3,500"],
                 ["Total", "£38,000"]],
                note="Finance checked these figures on 28 April.")
    table_slide(prs, "Three things have to happen before 1 June",
                ["Due", "Job", "Owner"],
                [["9 May", "Agree shift pattern with the site reps", "Amara Okafor"],
                 ["16 May", "Hire 14 people through the agency", "Ben Hart"],
                 ["30 May", "Train the new shift on the packing line", "Amara Okafor"]])
    bullets_slide(prs, "We stop the shift if it hasn't fixed shipping time by 31 July", [
        "Target: average days to ship back to 1 day or less",
        "Amara Okafor reports the figure every Monday",
        "If orders fall back below 19,000 a month, we review whether the shift is still needed",
    ])
    prs.save(os.path.join(OUT, "warehouse.pptx"))


def pricing():
    prs = new_deck()
    title_slide(prs, "Annual plan pricing", "Proposal for the leadership team")
    boxes_slide(prs, "Our pricing journey", [
        ("2021", "We launched the annual plan."),
        ("2023", "We added team accounts."),
        ("2025", "We refreshed the brand."),
    ])
    boxes_slide(prs, "Rollout plan", [
        ("Email existing customers", "Customer team, 21 March"),
        ("Update the price list", "Finance, 14 March"),
        ("New price live", "1 April"),
    ])
    bullets_slide(prs, "Test results", [
        "In a 6-week test, 1,240 of 2,400 visitors shown £96 bought the annual plan",
        "1,180 of 2,400 visitors shown £108 bought it",
        "Conversion fell from 51.7% to 49.2%",
        "Support tickets per annual customer rose from 2.1 to 3.4 a year between 2024 and 2026",
        "Support and hosting now cost £44 per annual customer a year, up from £31 in 2024",
    ])
    bullets_slide(prs, "Revenue impact", [
        "Revenue from 2,400 visitors at £96: £119,040",
        "Revenue from 2,400 visitors at £108: £127,440",
    ])
    bullets_slide(prs, "Why customers stay", ["Retention is excellent", "A loyal and engaged customer base",
                                              "Great feedback from the community"],
                  lead="Customers see strong value in the annual plan")
    table_slide(prs, "Renewals",
                ["Year", "Annual customers due to renew", "Renewed"],
                [["2025", "8,100", "86%"], ["2026", "9,300", "88%"]],
                note="Source: billing system, all annual customers.")
    bullets_slide(prs, "Risks", [
        "Some customers may react badly to a price rise",
        "The price has been tested on new visitors only, not on existing customers",
        "The two nearest competitors charge £120 and £132 for their annual plans",
    ])
    boxes_slide(prs, "Recommendation and next steps", [
        ("Pricing", "The annual plan has been £96 since 2021."),
        ("Timing", "1 April is the start of our financial year."),
        ("Decision", "Raise the annual plan to £108 for new customers from 1 April."),
    ])
    boxes_slide(prs, "Key takeaways", [
        ("Value", "Customers love the annual plan."),
        ("Growth", "Pricing is a powerful lever."),
        ("Confidence", "We are ready to move forward."),
    ])
    title_slide(prs, "Questions?", "Thank you")
    prs.save(os.path.join(OUT, "pricing.pptx"))


def update():
    prs = new_deck()
    title_slide(prs, "Support update, November", "Monthly update for the leadership team")
    bullets_slide(prs, "Agenda", ["Headlines", "Response times", "Backlog", "Hiring", "Looking ahead"])
    boxes_slide(prs, "Headlines", [
        ("Performance", "A solid month overall."),
        ("People", "The team is working hard."),
        ("Challenges", "Some challenges remain."),
    ])
    table_slide(prs, "Response times",
                ["Measure", "October", "November", "Target"],
                [["Median first response", "4.2 hours", "2.6 hours", "3 hours"],
                 ["Tickets answered", "5,900", "6,800", ""]],
                note="Source: helpdesk system, all tickets.")
    bullets_slide(prs, "Backlog", [
        "Open tickets older than 7 days: 310 at the end of October, 420 at the end of November",
        "The billing migration on 12 November generated 600 extra tickets",
        "Two people are working the old tickets full time from 1 December",
    ])
    bullets_slide(prs, "Hiring", [
        "2 of 3 open roles filled in November",
        "Offer made for the third role. Start date not agreed",
    ])
    boxes_slide(prs, "Looking ahead", [
        ("Quality", "Continue to focus on quality."),
        ("Speed", "Keep improving response times."),
        ("Team", "Support and develop our people."),
    ])
    title_slide(prs, "Thank you", "Any questions?")
    prs.save(os.path.join(OUT, "update.pptx"))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    tills()
    warehouse()
    pricing()
    update()
    print("Wrote tills.pptx, warehouse.pptx, pricing.pptx and update.pptx to", OUT)
