# FDC Day 1 — Micro Batch E (S101–S127)

Sub-Agent 6. 27 pieces, Day 1. No dataset. General research only. No invented numbers, no fake links.
Industries use the locked 59 list. Countries: Kuwait / Bahrain / Monaco / EU. Channel labels per locked media-type rule.
Video pieces: label "YouTube script + Instagram"; YouTube upload is BLOCKED-TOOL (no upload tool).

---

## S101 — UX Flow
- **Title / hook:** "The Plant Screen the Night Shift Can Read at 3 a.m." — a desalination operator flow where every alarm has one next step.
- **Media type:** interactive (spec)
- **Primary:** 58 Water / Desalination | **Fusion 2:** 44 Spatial Digital Twins | **Fusion 3:** —
- **Fusion logic:** The twin's live flow data is the same signal the operator UX must show; one data source, one buyer (the utility control room).
- **Output — interactive spec:** A 5-screen operator flow for an EU desalination plant. Screen 1 "Today": plant status cards (intake, membrane pressure, output), each card colour-coded, tap opens Screen 2 "Zone": a simplified twin map with one highlighted node. Screen 3 "Alarm": a single plain-language sentence, one primary button (the recommended action), one secondary (call engineer). Screen 4 "Trend": 24-hour sparkline, no numbers larger than the output total. Screen 5 "Sign-off": shift-handover note, 3 fields. Rules: one alarm per screen; max 2 buttons; text at 18px minimum; no red flash, steady amber only; offline mode keeps the last state. Prototype built as a static HTML/CSS click-through in the GitHub folder.
- **Channel draft:** GitHub + Notion — repo folder `prototypes/s101-plant-ux/` holds the click-through HTML and this spec; Notion page holds the 5-screen table for the utility design team.
- **Skill used:** Product Designer (UX Flow)
- **Thinking skills:** Design, Systems, Constraint, Inversion, Root Cause
- **Key insight:** Night-shift errors come from choice overload, not from missing data.
- **Decision made:** Cut the alarm screen to one action instead of a full diagnostic dashboard.
- **Risk killed:** Operator freezes at 3 a.m. and calls the wrong team.
- **Status:** PASS

---

## S102 — Design System
- **Title / hook:** "A Design System Built for Founders Who Ship at Night" — a component kit for Kuwait micro-SaaS with live revenue widgets inside.
- **Media type:** interactive (spec)
- **Primary:** 51 B2B Micro-SaaS | **Fusion 2:** 54 Growth / Revenue Analytics | **Fusion 3:** 48 GenAI
- **Fusion logic:** Small SaaS founders are the same buyer; they need analytics cards inside their dashboards and GenAI copy slots in the same components.
- **Output — interactive spec:** "Nightkit" design system, v0.1 spec. Tokens: 6 colours (ink, paper, signal-green, amber, slate, danger), 1 type scale (14/16/20/28), 4px grid, dark mode is the default because founders work late. Components: Button (3 states), Metric Card (label, value, delta arrow, sparkline), Alert, Table Row, Empty State, AI Draft Slot (shows a "draft, edit me" tag on any GenAI text), Revenue Mini-Chart. Rules: no drop shadows, 8px radius, metric values use tabular numerals, every GenAI output carries a visible "AI draft" chip. Page templates: Overview, Customers, Billing. Delivered as token JSON + component markdown in GitHub.
- **Channel draft:** GitHub + Notion — token JSON and component docs in the repo; Notion page holds the component decision log and the AI-chip rule.
- **Skill used:** Design System / UI
- **Thinking skills:** Systems, Architecture, Design, Pareto, Compounding
- **Key insight:** A small founder team cannot police brand drift, so the system must carry the rules by itself.
- **Decision made:** Make dark mode the default and add the AI-draft chip as a mandatory component.
- **Risk killed:** GenAI text ships without review and looks like the company's own promise.
- **Status:** PASS

---

## S103 — Installation
- **Title / hook:** "The Solar Field That Teaches Your Shadow to Work" — a visitor installation where guests stand on light cells and watch their shadow power a lamp.
- **Media type:** image (visual spec)
- **Primary:** 7 Renewable Energy | **Fusion 2:** 22 Civil Architecture / Engineering | **Fusion 3:** 44 Spatial Digital Twins
- **Fusion logic:** A solar site shares its land, structures and production data across the plant engineer, the pavilion architect and the digital twin that tracks output.
- **Output — visual spec (installation poster):** Format: A1 vertical poster + matching Instagram 4:5 crop. Layout: top third a single photograph-style render of a glass canopy in desert light; middle a top-down diagram of 12 ground tiles with a human silhouette and arrows from shadow to lamp; bottom a clean text band. Colour: sand beige #E8D9B8, deep solar blue #123A5C, signal yellow #F2B705 used only on arrows. Headline: "Your shadow is fuel here." Copy: "Stand on the tile. The lamp above you runs on the light your body blocks." Logo block bottom centre, small. Grid 12-column, generous margins, one idea per zone. Instagram crop keeps canopy and headline only.
- **Channel draft:** Instagram + LinkedIn — carousel post: slide 1 the poster, slide 2 the tile diagram, slide 3 the shadow-to-lamp flow; LinkedIn post explains the twin dashboard feeding the lamps.
- **Skill used:** Experiential Designer (Installation)
- **Thinking skills:** Visual, Lateral, Narrative, Design, Economic
- **Key insight:** People understand energy when they can see their own body change its path.
- **Decision made:** Use shadow-blocking instead of a screen-based energy game to keep the build simple and robust outdoors.
- **Risk killed:** Fragile electronics fail in desert heat and visitors learn nothing.
- **Status:** PASS

---

## S104 — Ad Key Visual
- **Title / hook:** "One Outfit, Three Addresses" — a fashion key visual shot from a Monaco marina to a resort terrace to a hotel suite.
- **Media type:** image (poster visual spec)
- **Primary:** 20 Fashion | **Fusion 2:** 11 Yacht / Car-Yacht Dealing | **Fusion 3:** 14 Resorts
- **Fusion logic:** The same luxury buyer moves between yacht, resort and wardrobe, so one garment story sells across all three partners.
- **Output — poster visual spec:** Format: 16:9 key visual + 4:5 Instagram crop. Layout: triptych split into three equal vertical panels with soft seams; panel 1 woman in a linen suit on a yacht deck, panel 2 same outfit on a resort terrace at dusk, panel 3 outfit on a chair in a hotel suite with the sea in the window. Colour: warm ivory, navy, brass gold accent. Type: thin serif headline across the top seam, "One outfit. Three addresses." Small caption bottom right: "Linen suit, resort collection." No price, no fake discount. Lighting: golden hour, natural shadows, no heavy retouching.
- **Channel draft:** Instagram + LinkedIn — Instagram carousel shows each panel alone, then the triptych; LinkedIn post talks about one wardrobe story across three hospitality partners.
- **Skill used:** Senior Visual Ads (Key Visual)
- **Thinking skills:** Visual, Strategic, Lateral, Narrative, Divergent + Convergent
- **Key insight:** Luxury buyers do not shop for clothes, they shop for a continuous day.
- **Decision made:** Drop the product close-up and keep the triptych format.
- **Risk killed:** A catalogue look that reads like a discount ad and cheapens the resort partner.
- **Status:** PASS

---

## S105 — OOH
- **Title / hook:** "The Charger That Tells You When the Grid Is Cheapest" — a roadside EV charging billboard that flips its message with grid load.
- **Media type:** image (poster visual spec)
- **Primary:** 24 Automotive / EV | **Fusion 2:** 9 Energy Storage / Transmission | **Fusion 3:** 43 Mobile / Edge AI
- **Fusion logic:** EV charging, grid storage and edge software share one charging site, one operator and one live price signal.
- **Output — poster visual spec:** Format: OOH 3:1 horizontal billboard, readable at 80 metres. Layout: left 40% a bold charge-pile silhouette with a small battery icon; right 60% a big two-line headline that changes by tariff window: Day "Charge at the quiet hour." Night "The grid is asleep. Charge now." Colour: charcoal background, electric lime accent only on the power line, white type. Type: heavy grotesque, all caps, headline 4x body. QR code corner-free; a short URL placeholder marked "to be set by operator". Rule: only two variants needed; no animation.
- **Channel draft:** Instagram + LinkedIn — static mockup of both variants; LinkedIn post explains the tariff-window logic for site owners.
- **Skill used:** Art Director (OOH)
- **Thinking skills:** Visual, Economic, Systems, Observation, Constraint
- **Key insight:** Drivers will wait if they feel smart, not if they feel rushed.
- **Decision made:** Tie the billboard to tariff windows instead of a fixed slogan.
- **Risk killed:** A static "charge here" board competes on price and gets ignored.
- **Status:** PASS

---

## S106 — Event
- **Title / hook:** "The Menu Written in Linen" — a Kuwait restaurant group launch where the tablecloth is the invitation and the menu.
- **Media type:** image (visual spec)
- **Primary:** 17 Restaurants | **Fusion 2:** 21 Textile | **Fusion 3:** 52 E-Commerce
- **Fusion logic:** One restaurant group buys linen, runs the dinner and sells the takeaway box online; the table linen carries all three.
- **Output — visual spec (event suite):** A launch night for 60 guests. Layout of key visual: square invitation, close-up of woven linen with the menu embroidered in dark thread, one word per fold. Colour: unbleached linen, date-brown, olive. Parts: (1) linen napkin invite with seat name; (2) table runner printed with the 5-course menu; (3) menu card on cotton paper; (4) takeaway box sleeve that repeats the stitch pattern and links to the online shop; (5) small sign at the door: "Please take your place setting home." Typography: one serif, embroidered feel. No plastic in the suite.
- **Channel draft:** Instagram + LinkedIn — Instagram carousel of invite, runner, sleeve; LinkedIn post on the supplier story for the restaurant group.
- **Skill used:** Experiential Designer (Event)
- **Thinking skills:** Visual, Narrative, Systems, Divergent + Convergent, Compounding
- **Key insight:** Guests remember what they can keep and reuse.
- **Decision made:** Send the tablecloth home as the gift instead of a branded bag.
- **Risk killed:** The event ends and the brand disappears with the napkins.
- **Status:** PASS

---

## S107 — Exhibition
- **Title / hook:** "A Map You Walk Through" — a Bahrain island exhibition where the floor is a live map of tides, ferries and reefs.
- **Media type:** image (visual spec)
- **Primary:** 15 Islands | **Fusion 2:** 10 Marine / Cruise | **Fusion 3:** 34 Earth Observation / GIS
- **Fusion logic:** Island tourism, marine access and GIS mapping share the same coastline data and one public visitor.
- **Output — visual spec (exhibition):** Format: exhibition hall plan + hero wall poster. Zones: Entry "You are here on the map", Reef Room (projected GIS map floor, visitors walk across), Ferry Line (a curved bench shaped like a route, departure times on wall), Future Shore (one wall of questions, no answers). Hero poster A0: a paper-cut map of the island with tide lines in three blues, headline "The island moves twice a day." Colour: sea teal, sand, coral red for the ferry line. Wayfinding: hanging signs with one word each. No screens with long text; each zone has one sentence.
- **Channel draft:** Instagram + LinkedIn — hero poster and zone plan; LinkedIn post describes the visitor flow for the tourism board.
- **Skill used:** Experiential Designer (Exhibition)
- **Thinking skills:** Visual, Narrative, Spatial systems, Observation, Design
- **Key insight:** Tides are the island's real schedule and visitors never see them.
- **Decision made:** Keep the exhibition screen-free and let the floor carry the data.
- **Risk killed:** A wall of statistics that visitors walk past.
- **Status:** PASS

---

## S108 — Pop-up
- **Title / hook:** "The Pop-Up That Sinks Every Night" — a Monaco pop-up built around a deep-sea story and a film set.
- **Media type:** image (poster visual spec)
- **Primary:** 12 Deep Sea | **Fusion 2:** 10 Marine / Cruise | **Fusion 3:** 19 Production Houses
- **Fusion logic:** A production house films the deep-sea story, the cruise line brings guests to shore, and the pop-up sells the story.
- **Output — poster visual spec:** Format: A2 pop-up launch poster + 4:5 Instagram crop. Layout: dark vertical poster; top half a deep-sea submersible light beam cutting down through black water; bottom half the pop-up room sketch with one lit doorway labelled "Dive room"; small film clapperboard mark bottom left. Colour: near-black blue #0A1A2A, beam white, single orange safety accent. Headline: "It opens at dusk. By midnight it is under water." Copy: "A ten-minute room from a deep-sea film. Step in. Lights go down." Type: condensed sans, large headline, one line body. Print on matte stock so it reads like film paperwork.
- **Channel draft:** Instagram + LinkedIn — poster mockup plus a 3-slide room plan; LinkedIn post on the production-house partnership.
- **Skill used:** Art Director (Pop-up Visual)
- **Thinking skills:** Visual, Narrative, Lateral, Pre-Mortem, Scarcity framing
- **Key insight:** A pop-up with an ending is easier to sell than one with a product.
- **Decision made:** Make the room a 10-minute timed experience tied to dusk.
- **Risk killed:** A pop-up that stays open too long and loses its reason to visit.
- **Status:** PASS

---

## S109 — Interactive Ad
- **Title / hook:** "Pick Your Corner" — a Kuwait F1-style interactive ad where fans choose a braking point and get a tailored highlight.
- **Media type:** interactive (spec)
- **Primary:** 18 Race Tracks / F1 | **Fusion 2:** 24 Automotive / EV | **Fusion 3:** 43 Mobile / Edge AI
- **Fusion logic:** The track, the EV manufacturer and on-device personalization share one race-day audience and one telemetry feed.
- **Output — interactive spec:** A 20-second vertical ad, 3 taps max. Screen 1: a corner filmed from the driver's eye, overlay "Brake now or hold?" with two tap zones. Screen 2: the chosen line plays; a short result card "Late brake: +speed, +risk" in plain words, no fake numbers. Screen 3: fan chooses "My driver profile" (Calm / Sharp / Steady) and gets one matching clip from the race-day library plus a link to the EV's energy-recovery explainer. Rules: runs muted, 3G-friendly, all data processed on device (edge), no account, tap targets 120px, total length under 45 seconds. Built as a simple HTML flow.
- **Channel draft:** GitHub + Notion — click-through HTML and storyboard in repo; Notion page holds interaction rules and data notes.
- **Skill used:** Creative Engineer (Interactive Ad)
- **Thinking skills:** Design, Computational, Game Theory, Observation, Constraint
- **Key insight:** Fans want a decision to make, not a clip to watch.
- **Decision made:** Keep personalization on-device instead of collecting fan accounts.
- **Risk killed:** Privacy flag on a motorsport ad and a drop-off at login.
- **Status:** PASS

---

## S110 — Universe Bible
- **Title / hook:** "The School That Watches the Planet" — a story world where students learn by following satellites over their own city.
- **Media type:** text (copy block)
- **Primary:** 53 Transmedia / EdTech | **Fusion 2:** 38 Satellite Communications | **Fusion 3:** 34 Earth Observation / GIS
- **Fusion logic:** Satellite operators need talent, schools need real materials, and Earth imagery gives the story its true backdrop.
- **Output — copy block (Universe Bible, 1 page):** World premise: "Every Tuesday, a class gets one pass of a satellite above its town and must decide what they are looking at." Rules: (1) all imagery is real and credited; (2) students never name countries, only coordinates; (3) each episode ends with one question, not an answer. Characters: the Teacher (asks), the Analyst (checks), the Ground Station Kid (links). Tone: curious, calm, never alarmist. Formats: 8-minute classroom episodes, 5-field lesson cards, a school radio segment. Prohibited: disaster speculation, military guessing, uncredited images. One-line logline: "They do not have a telescope. They have a timetable."
- **Channel draft:** LinkedIn + Notion — copy block in Notion; LinkedIn post for teachers and satellite comms teams to test the premise.
- **Skill used:** Copywriter (Universe Bible)
- **Thinking skills:** Narrative, Systems, Safety, First Principles, Compounding
- **Key insight:** The orbit timetable is the story engine and it is already real.
- **Decision made:** Ban disaster framing in the Bible so the world stays useful to schools.
- **Risk killed:** A fear-based space story that teachers cannot show.
- **Status:** PASS

---

## S111 — Story Arc
- **Title / hook:** "The Report That Said Wait" — a four-part arc about a lab that finds a signal and delays the answer on purpose.
- **Media type:** text (copy block)
- **Primary:** 55 Bioinformatics / Genomics | **Fusion 2:** 57 Medical AI | **Fusion 3:** 50 AI Safety
- **Fusion logic:** One hospital buyer runs the lab, buys the diagnostic AI and must sign off on its safety; the genome data is the shared system.
- **Output — copy block (story arc):** Logline: "A hospital lab finds a pattern in a child's genome. The software wants to tell the family today. The scientist asks for one more week." Arc: Part 1 "The Pattern" — the result arrives at 2 a.m., the model scores it high. Part 2 "The Hold" — the lead runs the sample again by hand; a second marker changes the reading. Part 3 "The Question" — the model cannot explain itself; the lab writes down what it does not know. Part 4 "The Wait" — the family is told the clear version, with limits stated first. Theme: speed is not the same as care. End card for each part: "What would you have done on Tuesday?"
- **Channel draft:** LinkedIn + Notion — arc in Notion; LinkedIn post for lab leads and clinical AI teams, framed as a question.
- **Skill used:** Scriptwriter (Story Arc)
- **Thinking skills:** Narrative, Safety, Second-Order, Inversion, Design
- **Key insight:** Trust is built in the delay, not the diagnosis.
- **Decision made:** Make the safety step the spine of the story, not a side note.
- **Risk killed:** A story that glorifies fast AI in a clinical setting.
- **Status:** PASS

---

## S112 — Cross-Platform
- **Title / hook:** "The Mine Report You Can Fly Through" — one drone inspection becomes a feed, a game and a weekly letter for Kuwait mining teams.
- **Media type:** transmedia
- **Primary:** 31 UAV / Drone / Robotics | **Fusion 2:** 47 Computer Vision | **Fusion 3:** 5 Mining
- **Fusion logic:** A drone inspects the mine, computer vision finds the cracks, and the mine operator pays for all three outputs from one flight.
- **Output — cross-platform spec:** One asset: a single drone survey of a quarry wall. Formats: (1) Live board — annotated crack map updated after each flight; (2) 60-second edit for the site team with three "look here" moments; (3) browser mini-map where safety officers walk the wall on a phone; (4) Weekly letter to the mine manager: one wall, one crack change, one action. Rules: same colour code everywhere (red = stop, amber = watch, grey = ok); all labels in plain words; no faces of workers; every edit ends with the next flight date. The landing format is the board, not a video.
- **Channel draft:** Reddit + Notion — r/mining-style community post on how drone surveys inform site teams (no promo); Notion page holds the full cross-platform map.
- **Skill used:** Cross-Platform Producer
- **Thinking skills:** Systems, Narrative, Observation, Computational, Pareto
- **Key insight:** The drone flight is cheap; the translation of its output to an action is the product.
- **Decision made:** Make the annotated board the core asset and let video, game and letter derive from it.
- **Risk killed:** Four separate formats that contradict each other and confuse the site team.
- **Status:** PASS

---

## S113 — Character System
- **Title / hook:** "Meet the Agents That Guard the Night" — a Bahrain security team turned into five named roles that staff can actually call.
- **Media type:** transmedia
- **Primary:** 46 Observability / Security | **Fusion 2:** 45 Agentic AI / Multi-Agent | **Fusion 3:** 49 ML Engineering
- **Fusion logic:** The same security operations buyer runs detection, multi-agent response and the models behind them; one alert team, one character set.
- **Output — character system spec:** Five characters in a security operations centre, each a real system role: "Watcher" (observability, sees the first anomaly), "Triage" (ranks alerts), "Fixer" (multi-agent response), "Scribe" (writes the incident note), "Coach" (retrains models after each event). Each card: one-line role, what it can do, what it must never do, who it escalates to, tone of voice for its messages. Visual: flat line-art avatars, one accent colour each (blue, amber, green, grey, violet), no human faces so staff do not over-trust them. Rule: every alert message starts with the character's name.
- **Channel draft:** Reddit + Notion — post in a security-ops community asking how teams name their automations; Notion page holds the five cards.
- **Skill used:** Character Designer
- **Thinking skills:** Narrative, Systems, Safety, Design, Game Theory
- **Key insight:** Staff trust an automated system more when they know its limits, not when it sounds human.
- **Decision made:** Use abstract avatars and write "must never do" on every card.
- **Risk killed:** Over-trust in an agent that sounds confident and acts beyond its scope.
- **Status:** PASS

---

## S114 — Launch Kit
- **Title / hook:** "A Mansion Announced by Its Doors" — a Monaco property launch where each door opens a separate part of the story.
- **Media type:** transmedia (launch kit)
- **Primary:** 16 Mansion | **Fusion 2:** 22 Civil Architecture / Engineering | **Fusion 3:** 14 Resorts
- **Fusion logic:** The property developer, the structural engineer and the resort operator share one site and one buyer; the launch kit shows all three.
- **Output — launch kit spec:** Kit parts: (1) Door cards — 6 numbered cards, each with a photo of one interior door and one sentence about the room behind it; (2) One 40-second film of doors opening in sequence; (3) a small printed plan of the house folded like a guest card; (4) 5 social stills, one per card; (5) a press note that names the engineering challenges in plain words. Sequence: cards released one per day, last card reveals the address to invited guests only. Palette: limestone, dark oak, pale sea blue. Rule: no price in any part; no fake scarcity.
- **Channel draft:** Reddit + Notion — r/architecture-style post on the door sequence idea (ask for critique, no listing); Notion page holds the kit checklist.
- **Skill used:** Launch Producer
- **Thinking skills:** Narrative, Divergent + Convergent, Pre-Mortem, Strategic, Design
- **Key insight:** A house is felt room by room, so the launch should move door by door.
- **Decision made:** Cut the floorplan from the public sequence and keep it as a guest-only print.
- **Risk killed:** A listing that looks like every other luxury launch and reveals privacy details too early.
- **Status:** PASS

---

## S115 — Product Designer Safeguards / Higher Ed
- **Title / hook:** "The AI Rulebook a First-Year Student Can Read in One Sitting" — Kuwait university safeguards drafted as a student-facing card.
- **Media type:** text (copy block)
- **Primary:** 50 AI Safety | **Fusion 2:** 53 Transmedia / EdTech | **Fusion 3:** 48 GenAI
- **Fusion logic:** Universities buy GenAI tools through edtech vendors, so safety, teaching and the model all meet in one classroom policy.
- **Output — copy block (student safeguards card):** Heading: "Using AI in your coursework: what is fine, what is not." Fine: brainstorming, explaining a concept, checking grammar, practice questions. Not fine: submitting AI text as your own, inventing sources, uploading other students' work, using AI in closed exams. Grey zone: AI helped you draft — say so in one line. Quote: "If you cannot explain it without the tool, do not hand it in." Footer: "Ask your tutor before, not after." Length: 6 lines, 12 words max per line. Also a matching 1-page lecturer version with two extra rules: disclose in assessment briefs, and check any vendor tool's data terms before class use.
- **Channel draft:** LinkedIn + Notion — card in Notion; LinkedIn post for teaching staff to adapt the wording.
- **Skill used:** Product Designer (Safeguards, Higher Ed)
- **Thinking skills:** Safety, Design, First Principles, Inversion, Constraint
- **Key insight:** A rule students can quote is a rule they can follow; long policies get ignored.
- **Decision made:** Write one card for students and one page for staff, and drop the full policy document.
- **Risk killed:** A 20-page policy that no student reads and no lecturer enforces.
- **Status:** PASS

---

## S116 — Copywriter PMM
- **Title / hook:** "Your Data Does Not Need a Round Trip" — product marketing copy for an EU edge-AI platform sold to telcos.
- **Media type:** text (copy block)
- **Primary:** 43 Mobile / Edge AI | **Fusion 2:** 40 5G / Open RAN | **Fusion 3:** 45 Agentic AI / Multi-Agent
- **Fusion logic:** Telcos run the 5G network, buy edge AI to cut latency, and want agents that act on what the edge sees.
- **Output — copy block (landing page):** Headline: "Your data does not need a round trip." Subhead: "Run the model where the signal is. Send the answer, not the raw stream." Three proof blocks (no numbers, only claims the product can keep): "Model runs at the base station." "Raw video stays on site." "Agents act on what the edge flags." Objection line: "Works with your existing 5G core — ask us how." CTA: "Book a 20-minute fit check." Footer: "For network and operations teams." Tone: short sentences, no buzzwords, no "revolutionary".
- **Channel draft:** LinkedIn + Notion — copy block with two alternate headlines; LinkedIn post targeting telco product leads.
- **Skill used:** Copywriter (PMM)
- **Thinking skills:** Design, Strategic, Economic, Narrative, Constraint
- **Key insight:** Telco buyers fear compliance more than they fear slow speed.
- **Decision made:** Lead with data staying on site, not with speed.
- **Risk killed:** A speed-only claim that a competitor can copy in a week.
- **Status:** PASS

---

## S117 — Creative Engineer
- **Title / hook:** "A Mine Twin That Updates When the Truck Moves" — a Monaco-built spatial twin for a critical-minerals site.
- **Media type:** interactive (spec)
- **Primary:** 44 Spatial Digital Twins | **Fusion 2:** 6 Metals / Critical Minerals | **Fusion 3:** 34 Earth Observation / GIS
- **Fusion logic:** The mine's mineral plan, terrain GIS and live truck positions are the same site data; one twin serves the operator and the mineral buyer.
- **Output — interactive spec:** A browser twin with 3 layers: (1) Terrain — GIS elevation from open survey data, toggleable; (2) Plan — mineral zones shown as translucent blocks, colour = extraction stage; (3) Live — truck and conveyor markers that move on a short delay loop, no real site data used. Interactions: click a truck to see its route and last stop; click a zone to see a plain-language status line ("Blasted, waiting haul"); time slider scrubs the last 24-hour loop. Rules: runs in 2D first, 3D optional; uses demo data only with a visible "demo" badge; loads under 3 seconds on a mid-range laptop.
- **Channel draft:** GitHub + Notion — working demo page and layer code in repo; Notion page holds the data-layer notes and demo badge rule.
- **Skill used:** Creative Engineer
- **Thinking skills:** Architecture, Computational, Systems, Design, Constraint
- **Key insight:** A twin does not need photorealism to help; it needs honest timing.
- **Decision made:** Build a 2D map with demo data and label it clearly, instead of waiting for a full 3D site scan.
- **Risk killed:** A beautiful twin that is slow, unlabelled and mistaken for live mine data.
- **Status:** PASS

---

## S118 — Impact Producer
- **Title / hook:** "The River That Has a Schedule" — a short impact film on Bahrain hydrology, desalination and solar pumping.
- **Media type:** text (copy block)
- **Primary:** 59 Hydrology | **Fusion 2:** 58 Water / Desalination | **Fusion 3:** 7 Renewable Energy
- **Fusion logic:** Water planners, desalination operators and solar developers share the same aquifer, plant and pump budget.
- **Output — copy block (impact film brief):** Working title: "The River That Has a Schedule." Format: 6-minute documentary short, 3 voices: a hydrologist mapping the aquifer, a plant operator, a farmer with a solar pump. Structure: 0:00 water at dawn rising; 0:40 the hydrologist's map on a desk; 2:00 the plant's intake; 3:30 the farmer opens the valve when the sun is up; 5:00 what the next dry year looks like without a plan. Rules: every claim traced to a named source; no "devastating" language; end card lists the three partner organisations to contact. Purpose: support a local water fund, not sell a product.
- **Channel draft:** LinkedIn + Notion — full brief in Notion; LinkedIn post for water and climate funders to review.
- **Skill used:** Impact Producer
- **Thinking skills:** Narrative, Systems, Safety, Root Cause, Second-Order
- **Key insight:** People fund water when they see the schedule, not the crisis.
- **Decision made:** Drop crisis footage and structure the film around daily timing decisions.
- **Risk killed:** A doom film that raises sympathy and no money.
- **Status:** PASS

---

## S119 — Brand Designer
- **Title / hook:** "One Guest Journey, Three Doors" — a Monaco hospitality brand identity where hotel, resort and restaurant share one mark.
- **Media type:** image (visual spec)
- **Primary:** 13 Hotel | **Fusion 2:** 14 Resorts | **Fusion 3:** 17 Restaurants
- **Fusion logic:** Guests stay in the hotel, move to the resort and eat at the restaurant; one operator owns the whole journey.
- **Output — visual spec (brand board):** Mark: a single arched door drawn in one continuous line, same width in all sizes. Colour: stone white, deep harbour navy, one warm brass accent. Type: a quiet humanist sans for wayfinding, a high-contrast serif for names only. Layout of brand board: top row mark + wordmark; middle row three lock-ups with the same mark and different sub-labels (Hotel / Resort / Kitchen); bottom row sample: key card, menu cover, towel label, lift sign. Rule: the mark never changes colour per venue; only the sub-label does. No crests, no fake heritage year. Voice line: "Arrive once. Stay for the day."
- **Channel draft:** Instagram + LinkedIn — brand board carousel; LinkedIn post on the single-mark decision for hospitality operators.
- **Skill used:** Brand Designer
- **Thinking skills:** Visual, Systems, Strategic, Design, Pareto
- **Key insight:** Guests do not buy three brands; they buy one continuous stay.
- **Decision made:** Keep one mark across three venues and let the sub-label do the work.
- **Risk killed:** Three unrelated identities that make a guest start over at every door.
- **Status:** PASS

---

## S120 — Graphic Designer
- **Title / hook:** "The Poster That Shields Your Flight" — a EU poster turning cosmic radiation into a pilot's daily check.
- **Media type:** image (poster visual spec)
- **Primary:** 36 Cosmic Radiation | **Fusion 2:** 35 Space / Mission Control | **Fusion 3:** 57 Medical AI
- **Fusion logic:** Radiation dose data matters to mission control, air crews and the clinicians who read long-term health signals.
- **Output — poster visual spec:** Format: A2 poster, also 1080x1350 social version. Layout: centred vertical composition. Top: a single thin white ray crossing deep indigo to a small aeroplane silhouette; middle: a clean dose-scale bar drawn as a ruler with three marked bands labelled "sea level", "cruise", "polar route" (labels only, no invented numbers); bottom: headline and one line. Colour: indigo #101B3D, soft white, pale amber on the middle band. Headline: "The sky has a dose." Copy: "Crew schedules and routes change how much of it you meet." Type: geometric sans, headline set tight, body left-aligned. Print: matte, no gloss.
- **Channel draft:** Instagram + LinkedIn — poster and social crop; LinkedIn post for aviation-medicine and space-weather readers.
- **Skill used:** Graphic Designer
- **Thinking skills:** Visual, Scientific, Observation, Design, Safety
- **Key insight:** A scale with no numbers teaches the idea faster and avoids fake precision.
- **Decision made:** Use a labelled scale, not a graph with invented figures.
- **Risk killed:** A poster that looks scientific but contains made-up data and gets dismissed.
- **Status:** PASS

---

## S121 — CX Designer
- **Title / hook:** "One Screen for the Handler Who Has 40 Seconds" — a Kuwait air traffic management flow for voicing the next instruction.
- **Media type:** text (copy block + flow)
- **Primary:** 30 Air Traffic Management | **Fusion 2:** 28 Aviation Communication | **Fusion 3:** 43 Mobile / Edge AI
- **Fusion logic:** The same controller speaks on voice, uses the comms layer and gets AI suggestions in the same working position.
- **Output — copy block (CX flow):** The flow for one task: clear an aircraft to a new altitude. Steps: (1) system shows a suggested instruction as plain text, marked "suggestion"; (2) controller reads it once, edits if needed; (3) push-to-talk sends; (4) readback is captured; (5) mismatch is flagged in amber, not red, with one "repeat" button; (6) confirmation line closes the loop. Copy rules: never auto-send; suggestion text never looks like a command; every screen has a "last confirmed" line. Handover: outgoing controller sees open items in 3 lines. Tone: flat, calm, no praise messages.
- **Channel draft:** LinkedIn + Notion — flow in Notion; LinkedIn post for ATM and comms teams to critique.
- **Skill used:** CX Designer
- **Thinking skills:** Design, Safety, Systems, Constraint, Pre-Mortem
- **Key insight:** A suggestion shown as a command becomes a silent error.
- **Decision made:** Never auto-send and mark every suggestion as a suggestion.
- **Risk killed:** Controller accepts a wrong instruction in a 40-second task.
- **Status:** PASS

---

## S122 — GenAI Integrated Designer
- **Title / hook:** "The Pattern Book That Redraws Itself" — a Bahrain textile-to-fashion pipeline where GenAI drafts prints from the loom's own archive.
- **Media type:** image (visual spec)
- **Primary:** 48 GenAI | **Fusion 2:** 21 Textile | **Fusion 3:** 20 Fashion
- **Fusion logic:** The mill owns the archive, the designer owns the cut, the brand sells the garment; one pattern pipeline feeds all three.
- **Output — visual spec (pipeline board):** Four columns, left to right: (1) Archive — 6 scanned loom patterns, captioned by origin; (2) Draft — GenAI variations shown as rough tiles with a visible "AI draft" stamp; (3) Edit — a designer's hand-drawn correction on two tiles; (4) Garment — the final print on a simple long shirt sketch. Layout: clean 4-panel grid, arrows between columns. Colour: natural dye palette (indigo, madder red, unbleached cotton). Headline across the top: "The archive draws first. The designer decides." Rules: all GenAI tiles carry the stamp; no prompt text shown as art; no artist names used as prompts.
- **Channel draft:** Instagram + LinkedIn — pipeline board and before/after edit; LinkedIn post on keeping the designer's decision visible.
- **Skill used:** GenAI Integrated Designer
- **Thinking skills:** Visual, Computational, Design, Safety, Lateral
- **Key insight:** The value is in the edit step, not the generation step.
- **Decision made:** Show the human correction as a required column in every pipeline piece.
- **Risk killed:** AI prints presented as original heritage work and losing the mill's trust.
- **Status:** PASS

---

## S123 — Senior Visual Ads
- **Title / hook:** "You Cannot See the Air That Holds You Up" — a EU key visual for aerodynamic design software, shot as a wind-tunnel wing.
- **Media type:** image (poster visual spec)
- **Primary:** 26 Aerodynamics / CFD | **Fusion 2:** 25 Aircraft Design / CAD | **Fusion 3:** 27 Aerospace
- **Fusion logic:** The same engineering team runs the CAD model through CFD and validates against flight test; one buyer, one airframe model.
- **Output — poster visual spec:** Format: 16:9 key visual + square social crop. Layout: a wind-tunnel test section, black backdrop, a small wing model on a stand. Thin white streamlines wrap over the wing and leave the frame; a single red line marks the point where flow separates. Headline bottom left: "You cannot see the air that holds you up." Copy line: "See it before you build it." Colour: black, cool white, one red accent only. Type: light grotesque, headline in two lines, 10% of frame height. No fake CFD numbers, no company logos, no stock people.
- **Channel draft:** Instagram + LinkedIn — key visual and a crop showing the streamline detail; LinkedIn post for design and simulation engineers.
- **Skill used:** Senior Visual Ads
- **Thinking skills:** Visual, Scientific, First Principles, Design, Narrative
- **Key insight:** Engineers respond to a truthful flow image, not a polished jet.
- **Decision made:** Show the separation point in red and leave the rest of the image quiet.
- **Risk killed:** A dramatic aircraft shot that looks like an airline ad and carries no proof.
- **Status:** PASS

---

## S124 — Brand Design Lead
- **Title / hook:** "The Network Is Launching Products Now" — a Monaco telecom brand voice for selling 5G developer tools.
- **Media type:** text (copy block)
- **Primary:** 39 Telecommunication | **Fusion 2:** 40 5G / Open RAN | **Fusion 3:** 51 B2B Micro-SaaS
- **Fusion logic:** The operator opens its 5G network to small software builders; one brand story must work for the telco and the startup buyer.
- **Output — copy block (brand voice):** Position: "A network you can build on." Personality: plain, builder-friendly, zero jargon. Voice rules: say what works, not what is "next-gen"; name the developer's outcome first; one call to action per post; never promise uptime in public copy. Sample lines: Manifesto: "We used to sell minutes. Now we sell the thing your app needs to run." LinkedIn post: "Your app is only as fast as the network under it. We opened ours to builders. Here is how to test it." Boilerplate (3 lines): what it is, who it is for, where to start. Words banned: revolutionary, seamless, unlock, next-gen.
- **Channel draft:** LinkedIn + Notion — voice rules and sample lines in Notion; LinkedIn post for network API and developer-relations leads.
- **Skill used:** Brand Design Lead
- **Thinking skills:** Strategic, Narrative, Economic, Design, Constraint
- **Key insight:** Developers trust a network brand that sounds like a tool, not a promise.
- **Decision made:** Ban uptime promises from public copy and keep them in the contract.
- **Risk killed:** A bold public claim that operations cannot guarantee and legal must pull.
- **Status:** PASS

---

## S125 — Senior Brand Marketing
- **Title / hook:** "The Metal That Moves the Grid" — a Kuwait mining brand campaign tying critical minerals to the energy transition.
- **Media type:** text (copy block)
- **Primary:** 5 Mining | **Fusion 2:** 6 Metals / Critical Minerals | **Fusion 3:** 7 Renewable Energy
- **Fusion logic:** The same mining group supplies metals for grid and solar build-out, so its brand story spans extraction and energy transition.
- **Output — copy block (campaign):** Campaign line: "The grid starts underground." Audience: buyers, regulators and local communities. Message pillars: (1) What we take; (2) How the site is restored; (3) Where the metal goes. Sample LinkedIn post: "Solar panels do not grow on roofs. Before the first panel, there is a hole, a permit and a promise about what the hole leaves behind. Here is what we do at [site], and how we plan to close the loop." Also: one banner line "Extract once. Use many times." Rules: no green claims without evidence; publish restoration milestones only when verified; community quotes only with consent.
- **Channel draft:** LinkedIn + Notion — campaign copy and pillar matrix in Notion; LinkedIn post for the group's communication team.
- **Skill used:** Senior Brand Marketing
- **Thinking skills:** Narrative, Strategic, Second-Order, Safety, Systems
- **Key insight:** A mining brand earns the energy story only by speaking first about restoration.
- **Decision made:** Put the restoration pillar first and hold any green claim until verified.
- **Risk killed:** Greenwashing allegation that damages both the mine and its energy partners.
- **Status:** PASS

---

## S126 — Experiential Designer
- **Title / hook:** "The Open Day Where the Grid Is a Model You Can Touch" — a EU nuclear site visitor centre with a storage handoff demo.
- **Media type:** image (visual spec)
- **Primary:** 8 Nuclear | **Fusion 2:** 9 Energy Storage / Transmission | **Fusion 3:** 7 Renewable Energy
- **Fusion logic:** Nuclear baseload, storage and renewables all balance on the same grid; the visitor centre tells that one story to one community.
- **Output — visual spec (visitor centre):** Floor plan with 4 zones: Safety Brief (5-minute wall, plain language), Core Model (cut-away reactor model, no real fuel), Grid Table (a shared tabletop model where visitors slide a dial between nuclear, wind and storage and watch the "supply" light match a fixed "demand" light), Exit Wall (one question: "What do you need to feel safe about this plant?"). Palette: concrete grey, safety amber, calm teal. Type: large, high contrast. Accessibility: all text at 22px minimum, audio version in two languages, clear paths. No glow-in-the-dark "radioactive" gimmicks.
- **Channel draft:** Instagram + LinkedIn — floor plan and Grid Table render; LinkedIn post on the engagement model for plant communication teams.
- **Skill used:** Experiential Designer
- **Thinking skills:** Design, Systems, Narrative, Safety, Inversion
- **Key insight:** Visitors do not need more facts about nuclear power; they need to feel the grid balance in their hands.
- **Decision made:** Build the interactive Grid Table and cut the 12-screen timeline exhibit.
- **Risk killed:** A museum-style exhibit that informs and still leaves distrust unchanged.
- **Status:** PASS

---

## S127 — AJFC Title-Field (Final)
- **Title / hook:** "The Well That Forgot Which Pipe It Sold From" — a final AJFC title-field for a Kuwait oil and gas operations role.
- **Media type:** text (copy block)
- **Primary:** 1 Oil | **Fusion 2:** 4 Gas / LNG | **Fusion 3:** 3 Offshore
- **Fusion logic:** The same operator runs the onshore oil field, the LNG plant and the offshore platforms; one title must cover all three.
- **Output — copy block (title field):** Lead title: "Offshore-to-LNG Operations Lead, Kuwait." Short form (for job boards, 60 characters): "Operations Lead — Oil, Gas and Offshore." Role summary (3 lines): "You run the chain from the offshore well to the LNG export line. You own the handoff between three teams that do not share a shift. You answer one question every morning: did the product arrive where it was sold?" Field rules: the title names the three asset types, not a rank; no invented specialty; no "visionary" adjective; keep it searchable for candidates who use the word "offshore". Alternate for internal use: "Asset Integration Lead (Oil / Gas / Offshore)."
- **Channel draft:** LinkedIn + Notion — title set and variants in Notion; LinkedIn post for operations and recruitment leads.
- **Skill used:** AJFC Title-Field Writer
- **Thinking skills:** Design, Systems, Narrative, Strategic, Constraint
- **Key insight:** A good operations title names the handoffs, not the hierarchy.
- **Decision made:** Ship the 60-character short title as the primary field and drop the "Visionary" prefix.
- **Risk killed:** A vague or oversized title that attracts the wrong candidates or misstates the role.
- **Status:** PASS

---

**Batch E result: PASS 27/27.**
