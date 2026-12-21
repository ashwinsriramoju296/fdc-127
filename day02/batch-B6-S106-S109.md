# FDC Day 2 B6 part 1 - Experiential+Ads S106-S109

No dataset (FDC). Four pieces, each 120+ words.

## S106 - Event - Observability / Security - EU

**Hook:** "A security conference where the badge is the demo."

**Event spec (one day, 180 guests, Lisbon, no talk over 9 minutes):** Name "Open Window". One room laid out as a detection war room: 14 tables, each screen showing a live synthetic alert stream built from the guests' own redacted logs, submitted two weeks ahead and anonymised on arrival. The NFC badge tapped at a table gives that guest a private copy of the stream on their phone. Every talk is one incident in three timestamps. Fusion logic: Observability, AI Safety and Earth Observation share the same buyer, a risk officer who must prove a system behaved, the same data type, time-series telemetry with alerts, and the same revenue line, audit-ready evidence. Output: a 12-page incident booklet printed that morning, and a transcript channel open for 30 days.

**Skill:** live event design and production.
**Thinking skills:** Audience modelling, Constraint, Systems thinking, Reduction, Payoff design.
**Key insight:** Security buyers trust an event that shows their own logs back to them more than one that shows a keynote.
**Decision:** One room, 9-minute talks, and the guest's own data as the content.
**Risk killed:** A conference that becomes a sponsor expo and leaves detection engineers with nothing to take home.
**Channel:** GitHub spec + Notion event deck.

## S107 - Exhibition - Computer Vision - Kuwait

**Hook:** "An exhibition where every visitor is a measurement, and nobody is photographed."

**Exhibition spec (6 weeks, 420 sqm, Kuwait City, no faces):** Title "Ground Truth". Six stations. A conveyor with 40 parts, defects annotated live above it, tolerance slider as the only control. A floor grid that draws the visitor's skeleton behind them, never a camera image. A hospital tray with 12 instrument types and a pose outline. A wall of 300 real mislabelled images, each with the reason it failed. A sand bench where density updates as the visitor moves it. A paper ledger where the visitor writes what should not be measured. Fusion logic: Computer Vision, Medical AI and Bio Instrumentation share annotation labour, camera hardware and the same hospital and factory buyers. Access: 1.1 m text heights, Arabic and English, wheelchair loop.

**Skill:** exhibition design and spatial storytelling.
**Thinking skills:** Ethics by design, Spatial reasoning, Data literacy, Restraint, Audience.
**Key insight:** Visitors believe a vision system when they see where it fails, so the failure wall is the centrepiece.
**Decision:** No camera image is ever displayed; all output is a drawing or a number.
**Risk killed:** A demo wall that shows perfect accuracy and gets torn apart by the first engineer who visits.
**Channel:** GitHub spec + Notion show plan.

## S108 - Pop-up - GenAI - Bahrain

**Hook:** "A pop-up where you buy the fabric you describe, and it exists in 20 minutes."

**Pop-up spec (10 days, 60 sqm, Manama, one print bay, two staff):** The shop sells 40 limited textile runs a day, each pattern generated that morning from a written brief. The visitor speaks one paragraph, "a pattern for a Bahraini summer shirt, low sun, salt on the glass", and gets four 60x60 cm printed panels in 20 minutes at BHD 18 each. The back wall shows the live queue, order number, panel, time. Patterns only, no generated faces. Fusion logic: GenAI, Textile and Fashion share the same print-cut-finish chain, the same buyer, small label owners and hotel retail buyers, and the same margin question, minimum order quantity. Output per run: an A5 index card with the brief, the seed and the print settings, so the buyer can reorder.

**Skill:** retail pop-up design and operations.
**Thinking skills:** Constraint, Supply chain reasoning, Customer empathy, Iteration, Pricing.
**Key insight:** Generative work becomes buyable at the moment it turns into a physical object with a reorder code.
**Decision:** Sell printed panels, never files, and cap the run at 40 a day.
**Risk killed:** A demo booth that produces pretty images and no order someone can repeat.
**Channel:** GitHub spec + Notion retail kit.

## S109 - Interactive Ad - ML Engineering - Monaco

**Hook:** "The ad is a 30-second model, and you race it."

**Interactive ad spec (portrait, 15-40s, one canvas, no download):** A tyre placement for a Monaco audience. The viewer drags one slider, grip, and the screen answers with a lap time and a moving line, because a 40 KB regression trained offline on 12,000 synthetic laps runs in the browser. At 15s a button appears, "beat 1:14.2". Beat it and the next frame is the tyre wall and the product name. Miss it and the frame shows the gap and where it went. Fusion logic: ML Engineering, Automotive and Race Tracks share lap telemetry, vehicle dynamics buyers and the same sponsor money. Every number is labelled simulated in the last frame. Output: one ad unit, one 8-page build note, one static fallback for networks that block canvas.

**Skill:** interactive ad design and performance budgeting.
**Thinking skills:** Performance reasoning, Constraint, Play mechanics, Honesty in data labelling, Fallback design.
**Key insight:** A slider the viewer moves is worth more than a video they skip, and the model is cheap enough to ship.
**Decision:** Ship a 40 KB model in the ad and label every number as simulated.
**Risk killed:** An interactive ad that takes 3 seconds to load and a claim the brand cannot defend.
**Channel:** GitHub repo + Notion build note.
