# FDC Day 05 — Batch B6: S106–S127 (22 micro pieces)

## S117 — A Creative Engineer for a CAD Library Nobody Opens

**Hook:** An aircraft design team has 4,000 parts modelled and a search box that returns nothing useful.

**Output (AJFC role field — Creative Engineer):** Field spec for the creative engineer role on an aircraft part library. Scope: turn the library into a tool a designer opens on purpose. Deliverables: a part index built on three keys only, function, interface and load range, each key derived from the model's own metadata and never hand typed; a search surface that returns a preview at 512 px with the bounding box, mass and material in one line; a duplicate finder that flags parts within 2 mm of each other and proposes one merge with the drawing reference; a viewer embed for the internal wiki with orbit, section and measure enabled; a script that regenerates the index nightly and fails loudly when metadata is missing. Acceptance: 400 parts indexed in the first week, duplicate report reviewed by two designers, no model edited by the tool. Non-goals: the role does not change part geometry or approve releases.

**Industries:** Primary: Aircraft Design / CAD (25) | Fusion 2: Spatial Digital Twins (44) | Fusion 3: Manufacturing (23) | Fusion logic: the design office owns the models and the drawings, the twin team owns the index and the viewer, the manufacturer owns the duplicate merge decision. One library, three owners. | Country: EU

**Skill:** Role field written from a real data surface. **Thinking skills (5):** Systems, Abstraction, Constraint, Evidence, Decision.

**Key insight:** A library fails on search, not on modelling. **Decision:** Build the index from existing metadata and forbid hand typing. **Risk killed:** A tool that becomes a second place to store parts.

**Channel draft (LinkedIn + Notion):** LinkedIn post on indexing a part library instead of rebuilding it; Notion page with the role field, the three keys and the acceptance list.

**Result:** PASS

---

## S118 — An Impact Producer for a Simulation Nobody Reads

**Hook:** A CFD team produces 60 cases a month and no decision maker has opened a case file in a year.

**Output (AJFC role field — Impact Producer):** Field spec for an impact producer inside an aerodynamics group, whose job is that a result changes a decision. Scope: own the path from a solved case to a decision record. Deliverables per study: a one-page findings sheet, four figures maximum, each with axis units, case name and the mesh size; a change log that states what the team will now do differently, with a named owner and a date; a rejected-list of cases that changed nothing, kept so the group stops repeating them; a monthly review of 90 minutes where each owner reports one action and one block; a numbering scheme so a figure quoted in a meeting can be found in 30 seconds. Rules: no figure without the mesh size, no conclusion without a change, no change without an owner. Non-goals: the role does not run solvers or choose turbulence models. Measure: decisions logged, not cases solved.

**Industries:** Primary: Aerodynamics / CFD (26) | Fusion 2: ML Engineering (49) | Fusion 3: Aerospace (27) | Fusion logic: the CFD group owns the cases and the solvers, the ML team owns the surrogate that speeds the sweep, the aerospace programme owns the decision the case must change. One decision, three inputs. | Country: Kuwait

**Skill:** Role field written from a decision gap. **Thinking skills (5):** Systems, Evidence, Economic, Inversion, Decision.

**Key insight:** An unread case is a case that changed nothing. **Decision:** Count logged decisions and stop counting solved cases. **Risk killed:** A simulation group that keeps producing and never moves a design.

**Channel draft (LinkedIn + Notion):** LinkedIn post on measuring simulation by decisions; Notion page with the role field, findings sheet template and the change log.

**Result:** PASS

---

## S119 — A Brand Designer for a Company That Signs a Contract Per Client

**Hook:** An aerospace supplier has a brand built for a consumer and a business that runs on three contracts.

**Output (AJFC role field — Brand Designer):** Field spec for the brand designer role on an aerospace supplier identity. Scope: own one identity that survives a bid document, a hangar floor and a 6 mm engraved plate. Deliverables: a mark that reads at 6 mm and at 6 m, tested at both sizes before approval; a wordmark with a fixed tracking value and one fallback that everyone can install; a document system for bids, 3 heading sizes, 1 table style, 1 figure caption style, all with the page geometry defined in millimetres; a surface kit for hangar signage, flight-case labels and tool tags, each with material, fixings and a fade rating; a co-brand lockup rule for the three client logos that always appear; an approval route with two names. Rules: no gradients, no photography in bid documents, no logo animation. Non-goals: the role does not write bid copy or choose the type licence.

**Industries:** Primary: Aerospace (27) | Fusion 2: Manufacturing (23) | Fusion 3: Defence Electronics (33) | Fusion logic: the aerospace supplier owns the bid and the hangar, the manufacturer owns the materials and the marking process, the defence electronics firm shares the same procurement audience and co-signs the co-brand rule. One identity, three surfaces. | Country: Bahrain

**Skill:** Role field written from a procurement surface. **Thinking skills (5):** Constraint, Evidence, Systems, Economic, Decision.

**Key insight:** A supplier identity is judged on a bid cover and a tool tag. **Decision:** Test the mark at 6 mm and 6 m before anything else is drawn. **Risk killed:** A rebrand that cannot survive print, engraving and a client lockup.

**Channel draft (LinkedIn + Notion):** LinkedIn post on designing an identity for procurement; Notion page with the role field, the document system and the surface kit.

**Result:** PASS

---

## S120 — A Graphic Designer for a Radio Room With Twelve Screens

**Hook:** An aviation communications provider has twelve screens in a room and no visual order across them.

**Output (AJFC role field — Graphic Designer):** Field spec for the graphic designer role on an operations room interface set. Scope: own legibility across twelve screens and one printed wall board. Deliverables: a grid spec at 1920x1080 and 3840x2160 with a 12-column base and a safe area of 40 px; a status palette of five states with contrast ratios stated and a colour-blind check on each pair; a numeric type style with tabular figures, fixed decimal places and a stated alignment rule; a chart set of four forms only, line, bar, dot plot and gauge, each with axis and label rules; a printed wall board at 1200x900 mm with 40 mm numerals readable at 6 m; a handover pack with tokens exported for the front-end team. Rules: no red and green as the only difference, no icons without a label, no animation on a status change. Non-goals: the role does not write the alert logic.

**Industries:** Primary: Aviation Communication (28) | Fusion 2: Telecommunication (39) | Fusion 3: Observability / Security (46) | Fusion logic: the comms provider owns the room and the traffic, the telecom operator owns the link and the latency figures, the observability team owns the alert states. One screen set, three data owners. | Country: Monaco

**Skill:** Role field written from an operations room. **Thinking skills (5):** Constraint, Evidence, Systems, Abstraction, Decision.

**Key insight:** In an ops room, typography is a safety feature. **Decision:** Fix tabular figures and five states before drawing any chart. **Risk killed:** A dashboard that looks modern and fails at 6 m.

**Channel draft (LinkedIn + Notion):** LinkedIn post on designing for people who watch screens for eight hours; Notion page with the role field and the token pack.

**Result:** PASS

---

## S121 — A CX Designer for a Tracking Page People Check in a Panic

**Hook:** A flight tracking product has 40,000 daily visitors and the top support ticket is "where is it".

**Output (AJFC role field — CX Designer):** Field spec for the customer experience designer role on a flight tracking product. Scope: own the first 10 seconds and the last 10 seconds of every visit. Deliverables: a first-screen rule that answers three questions above the fold, what is flying, where it is now and when it lands, each in one line with a timestamp and a source; a confidence label on every position, live, delayed, estimated, with the age of the last update shown in seconds; an uncertainty cone drawn to a stated radius rather than hidden; a disruption state that names the reason, the changed time and who was notified; a share card that carries the same three answers so a screenshot stays true; a support deflection page with the six real causes of the top ticket. Rules: no spinner longer than 2 seconds without text, no position shown without a source, no estimate styled like a live fix. Non-goals: the role does not change the data feed.

**Industries:** Primary: Surveillance / Flight Tracking (29) | Fusion 2: Growth / Revenue Analytics (54) | Fusion 3: 5G / Open RAN (40) | Fusion logic: the tracking product owns the feed and the map, the analytics team owns the ticket data and the drop-off, the network provider owns the latency the confidence label reports. One screen, three truths. | Country: EU

**Skill:** Role field written from a support ticket. **Thinking skills (5):** Empathy, Evidence, Inversion, Constraint, Decision.

**Key insight:** A tracking page is used in a panic and must answer before it decorates. **Decision:** Put a source and an age in seconds beside every position. **Risk killed:** A map that looks live and cannot be trusted.

**Channel draft (LinkedIn + Notion):** LinkedIn post on designing a tracking page for a worried person; Notion page with the role field and the state list.

**Result:** PASS

---

## S122 — A GenAI Integrated Designer for a Control Room Manual

**Hook:** An air traffic management team has a 400-page manual and a new controller who needs twelve pages of it tonight.

**Output (AJFC role field — GenAI Integrated Designer):** Field spec for the generative design role on an ATM procedure manual. Scope: own the pipeline that turns an approved manual into a task-specific brief without inventing procedure. Deliverables: a chunking scheme tied to procedure numbers, so every generated answer cites the section it came from; a retrieval set built only from approved documents, with a version stamp and a date; a prompt set of 8 fixed tasks, each with a required citation count and a refusal rule when the source does not exist; a human review step where a duty controller signs each answer before it is shown to a trainee; an answer layout with the procedure number, the citation and the reviewer name in the footer; an evaluation set of 50 real questions with the correct section held by the training lead. Rules: no answer without a citation, no answer outside the approved set, no generated procedure text ever. Non-goals: the role does not approve procedures.

**Industries:** Primary: Air Traffic Management (30) | Fusion 2: GenAI (48) | Fusion 3: AI Safety (50) | Fusion logic: ATM owns the procedures and the duty roster, the genAI team owns retrieval and prompt design, the safety team owns the refusal and review rules. One answer, three gates. | Country: Kuwait

**Skill:** Role field written from a citation requirement. **Thinking skills (5):** Evidence, Constraint, Systems, Safety, Decision.

**Key insight:** In a control room, an uncited answer is a wrong answer. **Decision:** Require a procedure number and a reviewer name in every generated answer. **Risk killed:** A model that paraphrases a procedure and gets a clearance wrong.

**Channel draft (LinkedIn + Notion):** LinkedIn post on generative tools that must cite a procedure; Notion page with the role field, the prompt set and the evaluation set.

**Result:** PASS

---

## S123 — Visual Ads for a Drone That Flies in Dust

**Hook:** A drone maker shows clean blue sky in every ad and sells to people who work in brown air.

**Output (AJFC role field — Senior Visual Ads):** Field spec for the senior visual ads role on a commercial drone campaign. Scope: own three executions that prove the machine in bad conditions. Execution 1, the dust column: a single frame at 1/2000 s of the drone hovering 3 m above a gravel pile, rotor wash visible as a brown cone, the aircraft sharp, the background gone, headline in four words naming the flight time. Execution 2, the split frame: one image, top half the pilot's screen, bottom half the ground, the same moment in both, no arrows, no circles, just the time code in each corner. Execution 3, the swap: four frames in sequence, the same inspection job done by ladder, scaffold, drone and drone again at night, each with the duration printed, no people's faces. Rules: no blue sky, no renders, no composite of two flights presented as one, weather conditions stated in the caption with wind speed. Deliverable: three master images, three crops each, one caption set.

**Industries:** Primary: UAV / Drone / Robotics (31) | Fusion 2: Mining (5) | Fusion 3: Computer Vision (47) | Fusion logic: the drone maker owns the aircraft and the flight log, the mine owns the site and the safety rules, the vision team owns what the camera actually resolves. One image, three claims backed. | Country: Bahrain

**Skill:** Role field written from a bad-weather use case. **Thinking skills (5):** Evidence, Inversion, Constraint, Economic, Decision.

**Key insight:** A drone ad should show the worst air it flies in, not the best. **Decision:** Shoot in rotor wash and print the wind speed in every caption. **Risk killed:** A campaign of clean renders that fails the first site visit.

**Channel draft (LinkedIn + Notion):** LinkedIn post on advertising industrial machines in bad conditions; Notion page with the role field, the three executions and the caption set.

**Result:** PASS

---

## S124 — A Brand Design Lead for a Cockpit Supplier

**Hook:** A cockpit avionics supplier wins on certification and loses every pitch on presentation.

**Output (AJFC role field — Brand Design Lead):** Field spec for the brand design lead role at a cockpit systems supplier. Scope: own the identity, the pitch system and the display design language as one thing. Deliverables: an identity that works on a bezel, a nameplate and a 60-page certification dossier; a pitch template with a fixed page order, problem, architecture, certification path, integration cost, and no more than one diagram per page; a display design language stating four rules, contrast floor, glyph size at 60 cm viewing distance, alert hierarchy and night mode, all traceable to a certification clause; a photography standard for the test rig, three angles, fixed lighting, no retouching; a document control scheme with two approvers and a revision table. Rules: no stock imagery of pilots, no mock cockpit renders presented as product, no colour used to carry meaning alone. Non-goals: the role does not design the HMI logic.

**Industries:** Primary: Cockpit Avionics (32) | Fusion 2: Aircraft Design / CAD (25) | Fusion 3: Hardware / IoT / VLSI / Chip Design (42) | Fusion logic: the avionics supplier owns the displays and the certification, the airframer owns the cockpit geometry, the hardware team owns the bezel and the panel constraints. One language, three constraints. | Country: Monaco

**Skill:** Role field written from a certification constraint. **Thinking skills (5):** Constraint, Evidence, Systems, Abstraction, Decision.

**Key insight:** A cockpit supplier's brand is read in a dossier and on a bezel. **Decision:** Trace every display rule to a certification clause so the brand survives an audit. **Risk killed:** A rebrand that never reaches the hardware.

**Channel draft (LinkedIn + Notion):** LinkedIn post on brand systems for certified hardware; Notion page with the role field, the pitch template and the display rules.

**Result:** PASS

---

## S125 — Brand Marketing for a Defence Supplier That Cannot Name Its Clients

**Hook:** A defence electronics firm has 20 years of work it cannot show and needs a public story.

**Output (AJFC role field — Senior Brand Marketing):** Field spec for the senior brand marketing role at a defence electronics supplier. Scope: own a public narrative built from what can be shown, not from what cannot. Deliverables: a disclosure matrix listing each claim type, whether it can be public, the approver and the review date; a capability page that describes methods and standards, never platforms or clients; a hiring narrative that shows the lab, the test chamber and the calibration bench, where the work is visible and the customer is not; a trade show kit of three panels with process photography only, no weapons, no silhouettes; a public statement protocol for a press query, one page, two named contacts; a yearly review with legal and the programme leads. Rules: no client names, no country flags, no capability claims without a standards reference, no imagery of systems in service. Non-goals: the role does not approve export licences.

**Industries:** Primary: Defence Electronics (33) | Fusion 2: Aerospace (27) | Fusion 3: Radar Systems (37) | Fusion logic: the supplier owns the programmes and the disclosure limits, the aerospace partner owns the platform integration story, the radar group shares the test facilities and the standards language. One narrative, three clearance levels. | Country: EU

**Skill:** Role field written from a disclosure limit. **Thinking skills (5):** Constraint, Inversion, Evidence, Economic, Decision.

**Key insight:** A defence brand is built from the lab, where nothing is classified. **Decision:** Build the public story only on process photography and standards references. **Risk killed:** A marketing page that leaks a client by accident.

**Channel draft (LinkedIn + Notion):** LinkedIn post on marketing work you cannot show; Notion page with the role field and the disclosure matrix.

**Result:** PASS

---

## S126 — An Experiential Designer for a Map Nobody Can Walk

**Hook:** An earth observation firm shows satellite layers to planners who think in streets.

**Output (AJFC role field — Experiential Designer):** Field spec for the experiential designer role on a geospatial demo space. Scope: own a 40 sq m room where a satellite layer becomes a street decision. Deliverables: a 1:1000 physical relief model of one real district, 3 m by 2 m, cut from elevation data, with building footprints raised 8 mm; a projector rig mapping four layers onto the model, vegetation, heat, water flow and roof material, each with a legend plate at the model edge; a set of six magnetic markers a visitor places to propose a change, each marker triggering the projected consequence on the model from an approved scenario table; a control tablet with four buttons only, layer, time of day, scenario reset and capture; a capture station that prints the annotated model view on A3 in 20 seconds. Rules: one real district, real data vintages printed on the legend, no invented scenario outcomes, room dimmable to 40 lux. Non-goals: the role does not build the data pipeline.

**Industries:** Primary: Earth Observation / GIS (34) | Fusion 2: Civil Architecture / Engineering (22) | Fusion 3: Spatial Digital Twins (44) | Fusion logic: the EO firm owns the layers and the vintages, the engineering firm owns the district model and the scenario table, the twin team owns the projection and the capture. One room, three datasets. | Country: Kuwait

**Skill:** Role field written from a data-to-decision gap. **Thinking skills (5):** Abstraction, Systems, Evidence, Constraint, Decision.

**Key insight:** A planner trusts a layer when they can put a marker on it. **Decision:** Make the model physical and the scenarios fixed and approved. **Risk killed:** A demo room that impresses and produces no decision.

**Channel draft (LinkedIn + Notion):** LinkedIn post on making satellite data walkable; Notion page with the role field, layer list and scenario table.

**Result:** PASS

---

## S127 — The Title Field: One Sentence That Survives a Bad Week

**Hook:** Fifteen role titles describe what a creative research team does and none of them survive a budget meeting.

**Output (AJFC title-field — final):** The closing field of the AJFC set: the title itself, written as a specification. Rule 1, the title names the output, not the activity, so "Creative Research and GTM Engineering" becomes a phrase a buyer can repeat. Rule 2, every word must be defensible in one sentence with one example, and the example must exist as a file. Rule 3, the field holds three variants, a full title for a contract, a short one for a name badge and a spoken one for a phone call, all meaning the same thing. Rule 4, the title carries a scope line of 14 words maximum naming the domains it covers and the ones it refuses. Rule 5, the title is reviewed every 90 days against the work log, and any word without a recent example is cut. The field is complete when a stranger can read the title, ask one question and get an answer backed by a link. Output: one page, three variants, one scope line, one review date.

**Industries:** Primary: Space / Mission Control (35) | Fusion 2: Agentic AI / Multi-Agent (45) | Fusion 3: B2B Micro-SaaS (51) | Fusion logic: mission control supplies the discipline of a named role with a signed scope, the agentic team supplies the operating system the role runs on, the micro-SaaS market supplies the buyer who must repeat the title. One title, three tests. | Country: EU

**Skill:** Title design as a contract. **Thinking skills (5):** Abstraction, Evidence, Constraint, Economic, Decision.

**Key insight:** A title is a contract with a scope line and an expiry date. **Decision:** Cut any word that has no recent example in the work log. **Risk killed:** A title that grows one impressive word per quarter and means nothing.

**Channel draft (LinkedIn + Notion):** LinkedIn post on writing a title a buyer can repeat; Notion page with the three variants, the scope line and the 90-day review.

**Result:** PASS
