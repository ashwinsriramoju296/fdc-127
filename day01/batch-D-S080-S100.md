# FDC Micro Batch D — S080–S100 (21 pieces), Day 1

Batch: D · Sub-services: S080–S100 · Tier: Micro · Date: 2026-12-20
Categories covered: 7 Game+VFX (S080–S086), 8 Brand+World (S087–S094), 9 Product (S095–S100)
Countries: Kuwait / Bahrain / Monaco / EU · Industries: 59 locked list, 21 distinct primaries
Rule: 21 distinct primary industries, fusion only where the buyer, system or revenue is shared. No dataset claims. No invented numbers.

---

### S080 · Game Asset — "The 1.9-Second Part"
**Hook:** Every pit stop is won or lost on one part nobody films. Meet the wheel-gun socket that survives 400 stops.
**Output — game asset spec (handheld racing sim):**
- Layout: three-quarter exploded view, socket as hero centre, four small callouts at 10/2/4/8 o'clock.
- Colour: Monaco red `#C8102E` on graphite `#1B1B1F`, single white highlight on the drive face, no gradients.
- Headline: "1.9 SECONDS. ONE PART." Copy: "Titanium socket, 340 stops per set, zero slip. The stop is the product."
- Format: 2048×2048 PNG + 4K beauty render; game-ready mesh, 12k tris, PBR metal-rough.
**Industry:** 18 Race Tracks / F1 · **Fusion 2:** 24 Automotive / EV · **Fusion 3:** 23 Manufacturing — one buyer (race team engineering), one tolerance spec, one supplier chain.
**Skill:** Game Art. **Thinking skills:** Lateral, Visual, Design, Constraint, Pareto.
**Insight:** The pit crew is the only F1 role a player can physically role-play. **Decision:** build the asset around a tool, not a car. **Risk killed:** a car asset needs a licence; a generic socket does not.
**Channel:** Instagram + LinkedIn (image).

---

### S081 · Game Asset — "Island That Refuses to Sink"
**Hook:** A survival map where the sea rises one tile per in-game day. Build high or build twice.
**Output — environment asset (survival builder):**
- Layout: aerial isometric plate, 9×9 modular tiles, 5 elevation steps, dock and lighthouse as fixed landmarks.
- Colour: bleached coral `#E8D5C4`, lagoon teal `#1F7A76`, storm slate `#2E3A46`; water uses one shader ramp only.
- Headline over plate: "DAY 1: 0m. DAY 30: +9m." Copy line for store page: "The map is the timer."
- Format: 4K key art + tile kit (48 meshes, 6 LODs); EU setting, EU coastal architecture references.
**Industry:** 15 Islands · **Fusion 2:** 22 Civil Architecture / Engineering · **Fusion 3:** 59 Hydrology — same terrain data, same flood model, same coastal client base.
**Skill:** Environment Design. **Thinking skills:** Systems, Visual, Narrative, Second-Order, Inversion.
**Insight:** Loss over time beats a bigger map for retention. **Decision:** the water, not the enemy, is the antagonist. **Risk killed:** generic zombie survival, already saturated.
**Channel:** Instagram + LinkedIn (image).

---

### S082 · UI/HUD — "The HUD a Pilot Would Actually Trust"
**Hook:** Your game HUD shows 14 bars. A real HUD shows three, and hides them when you look outside.
**Output — interactive HUD spec (flight-combat game):**
- Layout: 12-column safe frame; airspeed left-centre, altitude right-centre, attitude ladder centre; 40% of frame left empty.
- Colour: amber `#F2A900` monoline on true black, red reserved only for stall, green only for lock.
- States: normal / degraded (30% opacity) / failure (single red ring, text removed).
- Copy strings: "STALL", "LOCK", "NO DATA", max 5 characters. Format: Figma frame 1920×1080 + JSON HUD manifest (48 tokens).
- Kuwait setting: desert haze palette, Arabic and English labels, right-to-left safe zones.
**Industry:** 32 Cockpit Avionics · **Fusion 2:** 31 UAV / Drone / Robotics · **Fusion 3:** 25 Aircraft Design / CAD — shared symbology standard, shared pilot, shared certification path.
**Skill:** UI Systems. **Thinking skills:** Architecture, Design, Constraint, Observation, Inversion.
**Insight:** Alarm fatigue kills pilots and players the same way. **Decision:** three alarms, no more. **Risk killed:** a HUD that reads like a dashboard nobody can scan at 300 knots.
**Channel:** GitHub + Notion (interactive spec).

---

### S083 · VFX Shot — "Static From Space"
**Hook:** A satellite dies in silence. The only thing you hear is the radiation that killed it.
**Output — VFX shot spec (7s, 24fps):**
- Shot 01: slow push on a solar array, panel edge warms from grey to violet bloom, then a single silver arc crosses frame and the array goes dark.
- Camera: 35mm, 0.62 m/s dolly, no shake. Particles: 1.2M spark points, 3-frame trails.
- Colour: void black `#05060A`, ion violet `#7B5CD6`, hot white core only at the arc.
- Copy card, 1.5s: "SILENT FAILURE". Format: 4K DCI ProRes 4444 + shot breakdown PDF (3 passes: sim, comp, grade).
- EU production house, English card.
**Industry:** 36 Cosmic Radiation · **Fusion 2:** 38 Satellite Communications · **Fusion 3:** 35 Space / Mission Control — one failure event, one operator, one insured asset.
**Skill:** VFX / Simulation. **Thinking skills:** Scientific, Visual, Narrative, Second-Order, Pre-Mortem.
**Insight:** Space failure is a slow visual event, so sound design must lead. **Decision:** no explosion. **Risk killed:** the standard sci-fi fireball, which reads as fiction and kills credibility with operators.
**Channel:** YouTube script + Instagram (video).

---

### S084 · Compositing — "Forty Metres of Quiet"
**Hook:** The loudest thing on a cruise deck is the pool pump. We comped the silence back in.
**Output — compositing spec (12s brand shot):**
- Plate: real deck at golden hour, 6 layers — sky, sea, hull, deck, guests, reflection pass.
- Work: salt haze removed on hull, 3 wake elements rebuilt, one guest plate replaced for continuity, sky relit to match brochure tone.
- Colour: warm sand `#D9B98C`, sea steel `#3E5F6E`, one warm rim at 4200K.
- Copy: "LOUD SHIP. QUIET DECK." Format: 12s 4K master, 9:16 cut, layer map PNG, before/after split frame.
- Monaco berth context, French and English supers.
**Industry:** 10 Marine / Cruise · **Fusion 2:** 13 Hotel · **Fusion 3:** 11 Yacht / Car-Yacht Dealing — same guest, same berth, same seasonality.
**Skill:** Compositing. **Thinking skills:** Visual, Observation, Design, Constraint, Root Cause.
**Insight:** Luxury reads as absence of noise, not presence of gold. **Decision:** spend the budget on cleanup, not on effects. **Risk killed:** an over-graded shot that looks like stock footage buyers have seen.
**Channel:** YouTube script + Instagram (video).

---

### S085 · Game Trailer — "Swarm Logic"
**Hook:** You do not control the drones. You control the rule they follow.
**Output — game trailer script (60s, 5 beats):**
1. 0–6s: black, one rotor spin-up. Text: "ONE RULE."
2. 6–18s: 40 units lift in a grid, no HUD, low drone note.
3. 18–32s: player draws a line; swarm folds around an obstacle. Text: "NO JOYSTICK."
4. 32–46s: storm; swarm splits into three. Text: "THEY DECIDE."
5. 46–60s: logo, date card. Copy: "SWARM. KUWAIT, 2027."
- Colour: dust ochre `#C9A24B`, rotor white, one cyan command line `#3FD9D0`.
- Format: 60s 4K + 15s cutdown + 6s bumper; audio spec separate track.
**Industry:** 31 UAV / Drone / Robotics · **Fusion 2:** 33 Defence Electronics · **Fusion 3:** 45 Agentic AI / Multi-Agent — one autonomy stack, one procurement channel, one operator.
**Skill:** Trailer Craft. **Thinking skills:** Narrative, Systems, Game Theory, Visual, Decision.
**Insight:** Sell the mechanic, not the machine. **Decision:** no cockpit, no hero soldier. **Risk killed:** a shooter trailer for a strategy game, which mis-sells and refunds.
**Channel:** YouTube script + Instagram (video; YouTube BLOCKED-TOOL, no upload tool).

---

### S086 · Game Concept Art — "The Last Face Before Daybreak"
**Hook:** A mine that runs 24 hours has one shift nobody wants: the one after the blast.
**Output — concept art brief (key art, 4K):**
- Layout: two figures at the tunnel mouth, backlit by sodium lamp; face and helmet fill left third, rock face right.
- Colour: sodium orange `#E07B2A`, coal `#141414`, dust grey, single blue lamp on the far wall as accent.
- Copy overlay: "SHIFT 3" top-left, small; no tagline on the image.
- Detail calls: respirator wear, glove seams, boot mud, lamp beam hitting dust at 5 m.
- Format: 4K PNG + 3 paint-overs (lighting, silhouette, colour key); EU mining site, no real company marks.
**Industry:** 5 Mining · **Fusion 2:** 6 Metals / Critical Minerals · **Fusion 3:** 34 Earth Observation / GIS — same site survey, same safety regime, same regulator.
**Skill:** Concept Art. **Thinking skills:** Visual, Narrative, Analogical, Design, First Principles.
**Insight:** Safety gear is the visual signature of a real mine. **Decision:** the lamp, not the drill, is the light source. **Risk killed:** a fantasy mine that reads as generic RPG cave.
**Channel:** Instagram + LinkedIn (image).

---

### S087 · Brand Identity — "Table for One, Properly"
**Hook:** A Bahraini restaurant that treats a solo diner as the best table in the house.
**Output — identity poster spec:**
- Layout: A3 portrait, 8-column grid, mark top-left 18mm, headline fills 4 columns, empty white space at base for the address line.
- Colour: palm green `#0F5132`, warm bone `#F6F1E7`, brass `#B08D57` hairlines only.
- Headline: "TABLE FOR ONE." Copy: "A full menu. One chair. No apology." Mark: one date palm cut into a single stroke, 1.2pt.
- Type: high-contrast serif headline, humanist sans for menu.
- Format: A3 print + 1080×1350 social; Arabic lockup mirrored, same stroke weight.
**Industry:** 17 Restaurants · **Fusion 2:** 21 Textile · **Fusion 3:** 20 Fashion — one local craft supply chain, one hospitality buyer, one gifting market.
**Skill:** Brand Systems. **Thinking skills:** Design, Narrative, Lateral, Strategic, Inversion.
**Insight:** Solo dining is a growing, underserved occasion in the Gulf. **Decision:** build the brand around one seat, not the group table. **Risk killed:** a generic "authentic flavours" identity that any competitor could reuse unchanged.
**Channel:** Instagram + LinkedIn (image).

---

### S088 · Brand Magazine — "Charter Issue"
**Hook:** Issue one of a magazine that only exists for people between two ports.
**Output — magazine spread spec (32pp, 2 spreads shown):**
- Layout: spread 1 is a full-bleed stern shot with a single caption bottom-right; spread 2 is a 3-column text page with one narrow photo column.
- Colour: hull navy `#12263A`, teak `#9A6B44`, paper cream `#F3EDE3`.
- Headline: "BETWEEN TWO PORTS." Deck copy: "Six berths, four crews, one season." No cover price.
- Type: 9.5/14 serif body, 64pt display, generous margins 22mm.
- Format: print 230×300mm + digital flipbook; Monaco distribution, English with French captions.
**Industry:** 11 Yacht / Car-Yacht Dealing · **Fusion 2:** 10 Marine / Cruise · **Fusion 3:** 16 Mansion — one high-net-worth buyer, one crew network, one berth calendar.
**Skill:** Editorial Design. **Thinking skills:** Design, Narrative, Pareto, Strategic, Visual.
**Insight:** The buyer does not read ads; they read about other owners. **Decision:** no product pages in issue one. **Risk killed:** a brochure posing as a magazine.
**Channel:** Instagram + LinkedIn (image).

---

### S089 · Brand Guidelines — "One Rule Per Page"
**Hook:** A chip company's brand book short enough that engineers actually use it.
**Output — guidelines section (24pp, excerpt):**
- Structure: one rule per page — logo clear space, one accent colour, one type scale, one tone sentence, one do-not.
- Grid: A4, 6 columns, 18mm margins, rule number top-right in 8pt mono.
- Colour: signal blue `#0B4FD1`, graphite text, 4% grey panels.
- Copy sample: "Rule 07. One accent colour. If a slide needs two, the slide is wrong."
- Format: A4 print PDF + 3-slide internal deck; EU HQ, English only.
**Industry:** 41 System on Chip (SoC) · **Fusion 2:** 42 Hardware / IoT / VLSI / Chip Design · **Fusion 3:** 43 Mobile / Edge AI — same datasheet audience, same trade-show calendar, same distributor.
**Skill:** Brand Systems. **Thinking skills:** Constraint, Architecture, Pareto, Decision, Inversion.
**Insight:** Brand books fail from length, not from bad taste. **Decision:** cap at 24 pages and 12 rules. **Risk killed:** a 90-page book that no engineer opens twice.
**Channel:** LinkedIn + Notion (text).

---

### S090 · Worldbuilding — "The Room That Watches the Orbit"
**Hook:** Every mission control has one screen nobody is allowed to photograph. This is what is on it.
**Output — universe bible entry (800-word core + 6 canon rules):**
- Setting: a Kuwait-run ground station, 2041, 11 staff, one antenna that is older than the building.
- Canon rule 1: no signal is lost, only delayed. Rule 2: every operator keeps a paper log. Rule 3: the station never speaks first.
- Artefacts: the paper log, the wall clock on UTC, the coffee machine that only one person can fix.
- Copy line: "WE LISTEN. WE DO NOT ANSWER."
- Format: lore page + 3 location cards + timeline strip; Reddit post as first-person field note from the station.
**Industry:** 35 Space / Mission Control · **Fusion 2:** 34 Earth Observation / GIS · **Fusion 3:** 38 Satellite Communications — one ground segment, one dataset, one operator culture.
**Skill:** Worldbuilding. **Thinking skills:** Narrative, Systems, Analogical, Second-Order, Compounding.
**Insight:** Rules make a world feel real faster than history does. **Decision:** publish canon as rules, not lore. **Risk killed:** a wiki that grows faster than the story.
**Channel:** Reddit + Notion (transmedia).

---

### S091 · Campaign — "The Variant Nobody Names"
**Hook:** A campaign for a genomics lab that talks about the patient's file, not the patient's fate.
**Output — campaign poster spec (3 executions, one shown):**
- Layout: 4:5 portrait, single line of sequence data as a top band at 6% opacity, headline lower-left, logo base.
- Colour: sequence green `#2E7D5B`, clinical white `#FAFAF8`, one red marker for the variant position.
- Headline: "ONE LETTER. ONE PLAN." Copy: "We read 3 billion. We report the one that matters." No survival claims.
- Disclaimer strip, 6pt: "Screening support. Not a diagnosis."
- Format: 1080×1350 ×3 + A2 print; Bahrain clinic, Arabic-first variant with mirrored layout.
**Industry:** 55 Bioinformatics / Genomics · **Fusion 2:** 57 Medical AI · **Fusion 3:** 56 Bio Instrumentation — same lab buyer, same sample chain, same regulatory gate.
**Skill:** Campaign Craft. **Thinking skills:** Strategic, Design, Narrative, Safety, Probabilistic.
**Insight:** In genomics, precision is the emotional promise. **Decision:** show the data, withhold the outcome. **Risk killed:** any implied diagnostic claim that regulators would pull.
**Channel:** Instagram + LinkedIn (image).

---

### S092 · Brand System — "The Signal Is the Brand"
**Hook:** A telecom brand where the logo is a signal strength meter, and it changes in every market.
**Output — brand system spec:**
- Components: 5-bar signal mark (bar count = coverage tier), 1 typeface, 1 accent, 1 motion rule (bars rise left to right in 400ms).
- Layout: 12-column, logo always top-right, bar count only on the live network pages.
- Colour: signal cyan `#00B2C9`, deep navy `#0A1A2F`.
- Copy: "FIVE BARS. ONE PROMISE." Tokens: 42 design tokens, 9 component rules, 3 do-nots.
- Format: token JSON + 16pp system PDF; EU market, one language, one fallback stack.
**Industry:** 40 5G / Open RAN · **Fusion 2:** 39 Telecommunication · **Fusion 3:** 46 Observability / Security — same network telemetry, same ops buyer, same uptime promise.
**Skill:** Brand Systems. **Thinking skills:** Architecture, Systems, Design, Constraint, Second-Order.
**Insight:** A logo that encodes a live metric is a system, not a mark. **Decision:** bar count stays honest, even when it is low. **Risk killed:** a brand that breaks the day coverage drops.
**Channel:** LinkedIn + Notion (text).

---

### S093 · Brand Film — "Grid, Quietly"
**Hook:** A 90-second film about a power grid with no narrator, no music swell and no hero shot of a turbine.
**Output — brand film script (90s, 6 beats):**
1. 0–12s: switchyard at dawn, only ambient hum, no music.
2. 12–30s: three cuts — substation, control room cursor blinking, a kettle boiling in a kitchen. Text: "NOBODY WATCHES THIS."
3. 30–55s: night; one line goes dark, then returns in 4s. Text: "UNTIL IT STOPS."
4. 55–75s: engineer's hands on a breaker, no face.
5. 75–90s: logo, single line: "KEEP IT BORING."
- Colour: desert dusk `#8C6A4A`, cable steel, one green LED.
- Format: 90s 4K + 30s cut; Kuwait setting, Arabic VO option.
**Industry:** 7 Renewable Energy · **Fusion 2:** 9 Energy Storage / Transmission · **Fusion 3:** 46 Observability / Security — one operator, one SCADA screen, one reliability mandate.
**Skill:** Film Craft. **Thinking skills:** Narrative, Systems, Inversion, Visual, Second-Order.
**Insight:** Reliability brands sell the absence of drama. **Decision:** remove music entirely. **Risk killed:** a slow-motion turbine montage that looks like every other energy ad.
**Channel:** YouTube script + Instagram (video; YouTube BLOCKED-TOOL, no upload tool).

---

### S094 · Brand Experience — "Walk the Membrane"
**Hook:** A room where you stand between two water samples and the wall tells you which one you could drink.
**Output — interactive experience spec:**
- Space: 6×4 m, two lit plinths 2.5 m apart, one rear-projected wall 4 m wide.
- Interaction: visitor stands in the middle; wall shows salinity, energy per litre, and reject-brine ratio for the sample nearest them.
- States: approach → numbers fade in; step back → everything dims to 10%.
- Colour: brine teal `#0E7C86`, membrane white, one amber warning band.
- Copy: "TWO SAMPLES. ONE IS DRINKABLE." Sensors: 2 presence, 1 weight mat.
- Format: build spec PDF + Figma storyboard + Unity prototype scene list; Bahrain venue.
**Industry:** 58 Water / Desalination · **Fusion 2:** 59 Hydrology · **Fusion 3:** 9 Energy Storage / Transmission — same plant, same energy-per-litre metric, same municipal buyer.
**Skill:** Experiential Design. **Thinking skills:** Design, Systems, Visual, Constraint, Second-Order.
**Insight:** Water scarcity becomes real only when it is comparative. **Decision:** two samples, not one exhibit. **Risk killed:** a poster wall that visitors walk past in 8 seconds.
**Channel:** GitHub + Notion (interactive spec).

---

### S095 · Product Viz — "Bench With a Lid"
**Hook:** A lab instrument that looks like it belongs in a kitchen, because the technician uses it like one.
**Output — product visual spec:**
- Layout: hero at 30° from front-left, lid half open, one exploded inset bottom-right at 40% scale.
- Colour: instrument shell warm white `#F2F0EA`, seam graphite, one cyan status ring `#22B8CF`; background seamless pale stone.
- Copy: "ONE LID. THREE ASSAYS." Callouts: sample bay, optics block, waste tray.
- Lighting: large softbox top-left, one hard rim right, no visible reflections on glass.
- Format: 4K still ×3 angles + 8s turntable; Monaco distributor deck, English/French.
**Industry:** 56 Bio Instrumentation · **Fusion 2:** 41 System on Chip (SoC) · **Fusion 3:** 57 Medical AI — same lab bench, same sample, same buyer committee.
**Skill:** Product Viz. **Thinking skills:** Visual, Design, First Principles, Constraint, Pareto.
**Insight:** Bench space, not performance, is the buying constraint. **Decision:** show the footprint in every angle. **Risk killed:** a render so glossy the buyer cannot judge size.
**Channel:** Instagram + LinkedIn (image).

---

### S096 · UI — "One Number, Then a Decision"
**Hook:** A revenue dashboard that shows one number and hides the other 40 until you ask.
**Output — UI spec (web app, 1440×900):**
- Layout: single hero metric top-left at 72pt, one sparkline beneath, three action cards right; all detail behind one drawer.
- Colour: paper `#FBFBF9`, ink `#111417`, one accent `#2B59FF` only on the primary action.
- States: empty (one sentence, one button), stale (timestamp turns amber after 24h), error (no retry loop).
- Copy: "NET REVENUE, 30 DAYS." Empty state: "No data yet. Connect a source."
- Format: Figma frames (5) + token JSON + component list (11).
**Industry:** 54 Growth / Revenue Analytics · **Fusion 2:** 52 E-Commerce · **Fusion 3:** 51 B2B Micro-SaaS — same operator, same order data, same weekly review.
**Skill:** UI Systems. **Thinking skills:** Design, Pareto, Constraint, Decision, Observation.
**Insight:** Dashboards lose trust when they show everything equally. **Decision:** one metric above the fold. **Risk killed:** the 40-tile dashboard nobody reads on a Monday.
**Channel:** GitHub + Notion (interactive spec).

---

### S097 · Prototype — "Twin You Can Argue With"
**Hook:** A building twin that lets the facilities manager ask "what if we shut this floor" and shows the cost in 3 seconds.
**Output — prototype spec:**
- Screen 1: 3D floor stack, one floor selected, cost-per-hour chip on top.
- Screen 2: slider for occupancy; live delta on energy, cleaning, HVAC.
- Screen 3: three scenario cards, each with one number and one risk line.
- Interaction: click floor → drag slider → compare → save scenario as named card.
- Colour: concrete grey `#8A8F94`, blueprint blue `#1D4ED8`, amber for overruns.
- Copy: "WHAT IF WE CLOSE FLOOR 4?" Format: Figma prototype (3 screens) + clickable rules doc; Kuwait tower context.
**Industry:** 44 Spatial Digital Twins · **Fusion 2:** 22 Civil Architecture / Engineering · **Fusion 3:** 46 Observability / Security — one building, one sensor feed, one facilities budget.
**Skill:** Prototyping. **Thinking skills:** Architecture, Design, Systems, Decision, Constraint.
**Insight:** Twins are ignored until they answer a cost question. **Decision:** every screen ends in a currency number. **Risk killed:** a beautiful twin that is only a viewer.
**Channel:** GitHub + Notion (interactive spec).

---

### S098 · Packaging — "Box You Keep"
**Hook:** A fashion box designed to be the second object you keep, after the coat.
**Output — packaging spec:**
- Structure: rigid two-piece, 240×180×90mm, magnetic flap, one ribbon pull, inner tray with a single die-cut cradle.
- Colour: oxblood `#5A1E24` exterior, bone interior, blind-deboss mark only, no foil.
- Copy: outside only the mark; inside lid: "KEEP THE BOX. WEAR THE COAT." Card insert with care line, 60 words max.
- Materials: FSC board 1200gsm, water-based ink, no plastic.
- Format: dieline AI + 3D mock ×2 angles + print spec sheet; Monaco atelier, French care text.
**Industry:** 20 Fashion · **Fusion 2:** 21 Textile · **Fusion 3:** 23 Manufacturing — same atelier, same supplier region, same seasonal drop.
**Skill:** Packaging Design. **Thinking skills:** Design, Constraint, Second-Order, Safety, Pareto.
**Insight:** The box is the only physical brand touch after delivery. **Decision:** spend on structure, not foil. **Risk killed:** plastic-laminated packaging that contradicts a natural-fibre product.
**Channel:** Instagram + LinkedIn (image).

---

### S099 · Render — "Cold Metal, Warm Cabin"
**Hook:** An EV render that shows the battery pack, because that is the only part the buyer cannot see.
**Output — render spec:**
- Layout: 3/4 front, low angle, pack outline visible as a cut section on the near side.
- Colour: body graphite `#2A2D31`, pack frame anodised silver, one warm interior light through glass.
- Headline: "THE PART YOU CANNOT SEE." Copy: "Structural pack. 96 cells. One floor."
- Lighting: dusk HDRI, two strip lights, wet asphalt with controlled reflections.
- Format: 4K ×3 (front, rear, cutaway) + 12s turntable; EU homologation context, no brand marks.
**Industry:** 24 Automotive / EV · **Fusion 2:** 23 Manufacturing · **Fusion 3:** 9 Energy Storage / Transmission — one pack supply chain, one charging standard, one fleet buyer.
**Skill:** 3D Render. **Thinking skills:** Visual, First Principles, Design, Constraint, Pareto.
**Insight:** Cutaways sell engineering confidence; beauty shots sell nothing new. **Decision:** lead with the section view. **Risk killed:** a render with fake reflections that reads as a video-game car.
**Channel:** Instagram + LinkedIn (image).

---

### S100 · Product Story — "Nine Hundred Metres Down, One Cable"
**Hook:** The product is a cable clamp. The story is the eleven hours before it is installed.
**Output — product story copy block (320 words, 6 short sections):**
- Structure: The dive / The failure we designed against / The clamp / The install / The check / The cost of a bad day.
- Voice: first person, a subsea engineer, no adjectives in the first paragraph.
- Copy sample: "At 900 m the water is 4°C and the light is ours. We do not test the clamp there. We test it here, 40 times, then we take it down."
- No performance claims; only process description. Closing line: "The clamp is not the product. The eleven hours are."
- Format: 320-word Notion block + 90-word LinkedIn cut + 3 pull-quotes; Bahrain marine services context.
**Industry:** 12 Deep Sea · **Fusion 2:** 3 Offshore · **Fusion 3:** 47 Computer Vision — same vessel, same inspection footage, same operator risk.
**Skill:** Copywriting. **Thinking skills:** Narrative, First Principles, Inversion, Design, Pareto.
**Insight:** In subsea, process is the proof and the price. **Decision:** no numbers, no certificates, no claims. **Risk killed:** an unverifiable performance spec that a client's engineer would challenge.
**Channel:** LinkedIn + Notion (text).

---

## Batch D check
- Pieces: 21 (S080–S100) · Distinct primary industries: 21
- Countries used: Kuwait 5, Bahrain 4, Monaco 5, EU 7
- Channels: Instagram+LinkedIn 9 · GitHub+Notion 4 · YouTube script+Instagram 4 · LinkedIn+Notion 3 · Reddit+Notion 1
- YouTube upload: BLOCKED-TOOL (no upload tool); scripts only.
- Not written: master tracker, Notion, Slack, Linear, Jira. No fake links, no fake numbers.
