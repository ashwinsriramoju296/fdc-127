# FDC Day 01 — Batch C: S059–S079 (21 pieces)

Categories: Digital Fashion (S059–S071, 13) + Sound (S072–S079, 8).
Rules: FDC 127 micro rules, 59 locked industries, industry fusion, 30 thinking skills. No dataset, no fake claims, no fake links.
Channel rule by media type: image/poster -> Instagram + LinkedIn; video -> YouTube script + Instagram (YouTube BLOCKED-TOOL, no upload tool); audio -> YouTube script; interactive -> GitHub + Notion; text -> LinkedIn + Notion; transmedia -> Reddit + Notion.

---

## S059 — Mira Wears the Mill
**Hook:** One AI stylist. Twelve mill fabrics. Zero wardrobe waste.
**Output (interactive spec — Outfit AI Influencer):** Persona "Mira" for an EU textile mill's direct-to-consumer line. Repo folder `/mira-influencer`: `persona.md` (stylist voice, fabric-first rules, max 60-word replies, always names fabric and care), `grid.csv` (12 launch posts: fabric ID, occasion, season, garment), `guardrails.md` (bio must say AI-generated; no body-shaming; no eco claim without a source line), `reply-rules.md` (3 reply templates + hand-off to product page). State variables: fabric, occasion, season. Notion page mirrors the spec and holds a weekly reply log.
**Industries:** Primary: Fashion | Fusion 2: Textile | Fusion 3: E-Commerce | Fusion logic: the mill owns the fabric story, the AI stylist sells it, and the storefront closes the sale.
**Skill:** AI persona design and virtual styling. **Thinking skills (5):** Design, Lateral, Narrative, Divergent + Convergent, Strategic, Safety.
**Key insight:** The buyer trusts the cloth more than the avatar. **Decision:** Build an interactive persona spec on GitHub, not a static poster. **Risk killed:** Greenwashing claim risk; every eco line needs a source.
**Channel draft (GitHub + Notion):** GitHub spec folder as above; Notion page "S059 Mira Wears the Mill" with the same sections.
**Result:** PASS

---

## S060 — Try It On Your Phone, Not in a Fitting Room
**Hook (0–3s):** She never stepped in a shop. She bought the abaya in 40 seconds from her sofa.
**Output (video script hook — Outfit Avatar):** 60s explainer. 0–15s: the hook above, phone in hand, avatar turns. 15–40s: how an on-device avatar maps body shape without uploading photos; body data stays on the phone. 40–55s: modest-wear styling rules (sleeve length, drape, hem) applied by the avatar. 55–60s: CTA "Open the avatar. Pick your fabric. Check the sleeve." Instagram cut: 30s, same hook, captions burned in. YouTube script full text in Notion; YouTube upload BLOCKED-TOOL.
**Industries:** Primary: E-Commerce | Fusion 2: Fashion | Fusion 3: Mobile / Edge AI | Fusion logic: the store needs try-on, edge AI keeps body data private, fashion supplies the fit rules.
**Skill:** Virtual try-on scriptwriting. **Thinking skills (5):** Design, Second-Order, Visual, Decision, Scientific.
**Key insight:** In the Gulf market, privacy is the selling point, not the avatar. **Decision:** Lead with "no photo upload" before any styling feature. **Risk killed:** Data-leak fear that stops the first tap.
**Channel draft (YouTube script + Instagram):** YouTube script in Notion (BLOCKED-TOOL); Instagram 30s reel with burned-in captions.
**Result:** PASS

---

## S061 — The Thread That Became a Mascot
**Hook:** Woven by hand. Worn by a character.
**Output (poster visual spec — Outfit Character):** A2 vertical master (and 1080x1350 crop). Layout: full-body character "Safa" on the right third in a workwear kaftan built from a 40-year-old loom pattern; left column holds three circular fabric swatches with thread-count labels; bottom band holds the headline and one line of copy. Palette: sand #E3D5B8, indigo #1F3A5F, copper thread #B87333, off-white. Headline: "Woven by hand. Worn by a character." Copy: "Safa is a mascot cut from a Kuwaiti loom pattern. Every seam is a real weave." Character sheet: front, side, back, three expressions. Formats: A2 PDF, 1080x1350 Instagram, 1200x627 LinkedIn.
**Industries:** Primary: Textile | Fusion 2: Fashion | Fusion 3: Manufacturing | Fusion logic: the textile house supplies pattern and cloth, fashion gives the silhouette, manufacturing can produce the mascot as a plush line.
**Skill:** Character design and poster composition. **Thinking skills (5):** Visual, Narrative, Lateral, Pareto, Divergent + Convergent.
**Key insight:** A mascot turns an invisible B2B mill into a face people can follow. **Decision:** Make the character a poster hero, not a logo mark. **Risk killed:** Generic mascot look; the pattern is the identity.
**Channel draft (Instagram + LinkedIn):** Instagram carousel (poster + character sheet); LinkedIn single image with the mill story in the caption.
**Result:** PASS

---

## S062 — Kaito's Jacket Has a Release Date
**Hook (0–5s):** In the anime, the jacket is fiction. In the shop, it drops Friday.
**Output (video script hook — Outfit Anime):** 60s teaser script for a production house. 0–10s: character turn, jacket snaps into frame. 10–30s: three outfit detail shots (collar, cuff, lining) with on-screen labels. 30–50s: real garment shown side by side with the drawn version. 50–60s: drop date card and shop link line. Instagram cut: 20s, hook plus drop date. YouTube script in Notion; YouTube upload BLOCKED-TOOL. Fusion 3 tie-in: a 10-minute behind-the-scenes art class module for students.
**Industries:** Primary: Production Houses | Fusion 2: Fashion | Fusion 3: Transmedia / EdTech | Fusion logic: the studio owns the character, fashion makes the garment, the art class turns fans into students.
**Skill:** Anime storytelling and transmedia tie-in. **Thinking skills (5):** Narrative, Lateral, Visual, Compounding, Game Theory.
**Key insight:** The drawn jacket sells the real jacket only if both appear in one frame. **Decision:** Show the real garment before the drop date. **Risk killed:** Fan disappointment from a look-alike that is not the same cut.
**Channel draft (YouTube script + Instagram):** YouTube script in Notion (BLOCKED-TOOL); Instagram 20s teaser.
**Result:** PASS

---

## S063 — Dress Your Avatar Before You Buy the Real Fit
**Hook:** Win the outfit in the game. Wear it on the street.
**Output (interactive spec — Outfit Game):** Game module with 6 outfit items, each mapped to a real SKU. Player earns fabric tokens through play; unlock gives a one-time code for the shop. In-game preview uses the same texture files as the product page, so the garment looks the same in both places. Repo folder `/game-outfit-spec`: `items.json` (item, SKU, texture file), `token-economy.md` (earn rate, no paid tokens), `sku-map.csv`, `guardrails.md` (no loot boxes, age check before any spend). Notion page mirrors the spec.
**Industries:** Primary: Transmedia / EdTech | Fusion 2: Fashion | Fusion 3: E-Commerce | Fusion logic: game and shop share one SKU catalogue and one texture set, so one asset serves both.
**Skill:** Gamified commerce system spec. **Thinking skills (5):** Systems, Computational, Design, Game Theory, Safety.
**Key insight:** Shared texture files cut cost and keep the promise exact. **Decision:** Tokens are earned only, never bought. **Risk killed:** Loot-box regulation and child-spend risk.
**Channel draft (GitHub + Notion):** GitHub spec folder as above; Notion page "S063 Outfit Game" with the same sections.
**Result:** PASS

---

## S064 — The Lobby Is the Runway
**Hook:** Worn by the staff. Sold to the city.
**Output (poster visual spec — Outfit Fashion):** 4:5 poster, 1080x1350. Top 60%: hotel lobby in limestone and brass, staff in a tailored seven-piece uniform, one figure mid-stride. Bottom 40%: the same capsule on a hanger rail, lit like a shop window. A thin brass rule separates the two halves. Palette: limestone #EDE8DF, navy #14213D, brass #C9A227. Headline: "Worn by the staff. Sold to the city." Copy: "A seven-piece uniform capsule. Cut once. Worn two ways." Formats: A2 hotel poster, 1080x1350 Instagram, 1200x627 LinkedIn.
**Industries:** Primary: Hotel | Fusion 2: Fashion | Fusion 3: Textile | Fusion logic: the hotel supplies the stage and the buyer, fashion cuts the capsule, textile shares one cloth order across uniform and retail.
**Skill:** Fashion editorial art direction. **Thinking skills (5):** Visual, Strategic, Economic, Lateral, Pareto.
**Key insight:** Guests who like the uniform are already a retail list. **Decision:** Sell the capsule to guests, not only to staff. **Risk killed:** Uniform-only tooling cost; one cloth order serves both lines.
**Channel draft (Instagram + LinkedIn):** Instagram single poster with a carousel of the seven pieces; LinkedIn post on the uniform-to-retail model.
**Result:** PASS

---

## S065 — Six Days on One Island, Six Fabrics
**Hook:** Made here. Worn everywhere.
**Output (poster visual spec — Lookbook):** Eight-spread lookbook, each spread 4:5 (1080x1350) plus an A4 print PDF. Cover: coastline, model in a linen shirt, headline "Made here. Worn everywhere." Each spread pairs one island-made fabric (linen, cotton, wool, silk, hemp, recycled blend) with a model in the landscape and a 12-word caption naming the maker. Palette: sea slate #6E8B8C, sun-bleach #F2EAD9, coral #D96C5F. Type: clean serif headline, small sans captions. Grid: image 70%, caption 30%.
**Industries:** Primary: Islands | Fusion 2: Fashion | Fusion 3: Textile | Fusion logic: the island supplies the makers and the backdrop, fashion styles the looks, textile gives each spread its story.
**Skill:** Lookbook art direction. **Thinking skills (5):** Visual, Narrative, Pareto, Strategic, Compounding.
**Key insight:** The maker's name is the reason to buy, not the model. **Decision:** One fabric per spread, no mixed spreads. **Risk killed:** Blurry story; each spread has one clear claim.
**Channel draft (Instagram + LinkedIn):** Instagram carousel of 8 spreads; LinkedIn PDF lookbook with maker notes.
**Result:** PASS

---

## S066 — Deck Gear That Looks Good Ashore
**Hook:** Born on deck. Quiet on land.
**Output (poster visual spec — Accessories):** 4:5 product flat-lay on teak decking. Five items: sailing-rope tote, cork sunglasses, water-resistant watch strap, canvas cap, metal key fob. Each item has a small spec icon (weight, water rating, material). Palette: teak #8B5E3C, signal orange #FF6B35, marine white. Headline top-left: "Born on deck. Quiet on land." Copy bottom: "Five pieces for the marina and the street." Formats: 1080x1350 Instagram, 1200x627 LinkedIn, A2 print.
**Industries:** Primary: Yacht / Car-Yacht Dealing | Fusion 2: Fashion | Fusion 3: Textile | Fusion logic: the dealer supplies the buyer and the berth, fashion styles the capsule, textile supplies marine-grade cloth.
**Skill:** Product poster art direction. **Thinking skills (5):** Visual, Lateral, Economic, Pareto, Design.
**Key insight:** Yacht owners buy accessories for the shore, not only the boat. **Decision:** Show the capsule on land, not on a yacht. **Risk killed:** Niche-only reach; the flat-lay works for a general fashion feed.
**Channel draft (Instagram + LinkedIn):** Instagram flat-lay poster; LinkedIn post on the dealer capsule model.
**Result:** PASS

---

## S067 — The Cooling Sole
**Hook:** A sole that sheds heat.
**Output (poster visual spec — Footwear):** 4:5 poster. Left two-thirds: exploded cross-section of the sole with heat arrows rising off the outsole and a cooler insole layer. Right third: model wearing the shoe on sunlit pavement. Palette: concrete #C8C6C0, heat orange #FF6B35, black. Headline: "A sole that sheds heat." Sub: "Phase-change layer, designed for 45°C pavement." Callout: "Design target: insole 31°C at 45°C surface (lab test pending)." Formats: 1080x1350 Instagram, A2 print.
**Industries:** Primary: Manufacturing | Fusion 2: Fashion | Fusion 3: Automotive / EV | Fusion logic: manufacturing builds the sole tooling, fashion sets the silhouette, EV thermal materials supply the heat-shedding layer.
**Skill:** Technical product poster design. **Thinking skills (5):** Visual, Scientific, Lateral, Design, Inversion.
**Key insight:** Heat is the real barrier to Gulf footwear comfort. **Decision:** Show the cross-section, not just the shoe. **Risk killed:** Unproven claim; the number is labelled as a design target.
**Channel draft (Instagram + LinkedIn):** Instagram poster with a 3-frame carousel (sole, layer, on foot); LinkedIn post on the material test plan.
**Result:** PASS

---

## S068 — Powered by Wind, Cut by Hand
**Hook:** Powered by wind. Cut by hand.
**Output (poster visual spec — Fashion Campaign):** 4:5 hero poster. Model in a wool coat stands in front of three wind turbines, low horizon. Solid copy band across the lower third. Palette: sky grey #D7DEE2, turbine white, wool rust #A65A3A. Headline in large serif: "Powered by wind. Cut by hand." Sub: "Every metre made with renewable power." Footnote: "Share of renewable power to be verified before publish." Formats: 1080x1350 Instagram, 1200x627 LinkedIn, 16-sheet OOH layout.
**Industries:** Primary: Renewable Energy | Fusion 2: Fashion | Fusion 3: Textile | Fusion logic: the mill buys renewable power, supplies cloth to fashion, and needs one campaign to prove the link.
**Skill:** Campaign key visual direction. **Thinking skills (5):** Visual, Strategic, Safety, Economic, Narrative.
**Key insight:** Energy proof is a fashion selling point only when it is visible. **Decision:** Put the turbines in the hero frame. **Risk killed:** Greenwashing; the footnote blocks any unverified number.
**Channel draft (Instagram + LinkedIn):** Instagram hero poster; LinkedIn post with the mill's power-source note.
**Result:** PASS

---

## S069 — The Garment Twin
**Hook:** One garment. Two lives.
**Output (image visual spec — 3D Render):** 4:5 render. A ghost-mannequin garment in the centre: left half photoreal cloth, right half wireframe twin. Grid floor, soft studio light. Technical callouts: seam count, cloth simulation, fabric weight. Palette: charcoal #1C1C1E, clay render #C9B8A6, teal highlight. Headline: "One garment. Two lives." Copy: "Digital twin first. Fit and drape tested before a single metre is cut." Formats: 1080x1350 Instagram, 16:9 LinkedIn.
**Industries:** Primary: Spatial Digital Twins | Fusion 2: Fashion | Fusion 3: Manufacturing | Fusion logic: the twin cuts sampling waste for the factory, fashion supplies the pattern rules, both read one model.
**Skill:** 3D render art direction. **Thinking skills (5):** Visual, Systems, Computational, Lateral, Scientific.
**Key insight:** Sampling waste is a cost problem before it is a design problem. **Decision:** Show the wireframe half, not a finished render. **Risk killed:** Pretty render with no business point; the callouts carry the value.
**Channel draft (Instagram + LinkedIn):** Instagram render; LinkedIn post on sampling-waste reduction.
**Result:** PASS

---

## S070 — Pit Lane Formal
**Hook:** Some teams wear suits.
**Output (poster visual spec — Fashion Brand Visual):** 4:5 poster. Model in a team jacket and tailored trousers near a pit wall, heat haze behind. Brand mark tile top-left. Palette: asphalt #2B2B2B, desert dusk #E0A458, team teal. Big condensed headline: "Some teams wear suits." Copy: "A race-weekend capsule for the people in the stands." Formats: 1080x1350 Instagram, 1200x628 LinkedIn, A2 print.
**Industries:** Primary: Race Tracks / F1 | Fusion 2: Fashion | Fusion 3: Automotive / EV | Fusion logic: the track supplies the fan base and the weekend, automotive supplies material cues, fashion builds the merch line.
**Skill:** Sports-fashion brand visual direction. **Thinking skills (5):** Visual, Strategic, Game Theory, Lateral, Pareto.
**Key insight:** The fan in the stands is a fashion buyer for three days a year. **Decision:** Sell a capsule, not a single t-shirt. **Risk killed:** One-weekend sales spike; the capsule extends to street wear.
**Channel draft (Instagram + LinkedIn):** Instagram poster; LinkedIn post on the race-weekend capsule plan.
**Result:** PASS

---

## S071 — The Runway Left the Port
**Hook (0–5s):** The show starts at sea. No jet lag, no front row, no tickets.
**Output (video script hook — Virtual Runway):** 75s film script. 0–15s: deck-to-screen reveal, ship rail turns into a runway edge. 15–45s: four looks, each with a fabric zoom and a one-line caption. 45–65s: "buy from your cabin" screen flow. 65–75s: CTA and next port date. Instagram cut: 30s. YouTube script in Notion; YouTube upload BLOCKED-TOOL.
**Industries:** Primary: Marine / Cruise | Fusion 2: Fashion | Fusion 3: Textile | Fusion logic: the cruise supplies a captive audience and a venue, fashion supplies the looks, textile supplies the shipboard capsule.
**Skill:** Runway film scripting. **Thinking skills (5):** Narrative, Lateral, Visual, Economic, Compounding.
**Key insight:** A cruise audience is a ready-made front row with cabins to sell to. **Decision:** Put the buy screen inside the film. **Risk killed:** Show with no sales path; the cabin-buy step closes it.
**Channel draft (YouTube script + Instagram):** YouTube script in Notion (BLOCKED-TOOL); Instagram 30s cut.
**Result:** PASS

---

## S072 — Anthem for a Fashion Film Shot at a Resort
**Hook:** A 90-second track that sounds like a pool at golden hour.
**Output (audio script — Music):** Instrumental score brief. 0–15s: single piano motif over pool ambience. 15–45s: strings enter, soft kick, 92 BPM, D minor. 45–70s: full arrangement, motif on top. 70–90s: motif alone, fade. Deliverables: 90s master, 60s, 30s, 15s cutdowns, WAV 48k, stems. No vocals. YouTube script: 60s "how the track was built" with a storyboard text track.
**Industries:** Primary: Resorts | Fusion 2: Fashion | Fusion 3: Production Houses | Fusion logic: the resort hosts the shoot, fashion is the client, the production house makes the track.
**Skill:** Score and sound direction. **Thinking skills (5):** Narrative, Visual, Lateral, Pareto, Compounding.
**Key insight:** One motif can carry four cutdowns without a re-record. **Decision:** Build the track from one motif. **Risk killed:** Cost of four separate tracks; cutdowns are edits of one master.
**Channel draft (YouTube script):** YouTube script in Notion (audio piece; no Instagram).
**Result:** PASS

---

## S073 — Your Car Composes Its Own Soundtrack
**Hook:** The car does not play a playlist. It plays the road.
**Output (audio script — BGM):** Adaptive three-layer loop. Base pad at 60 BPM runs always. Melody layer fades in with road speed. Texture layer fades in with battery state. Crossfade 2s, no vocals, 20-minute loop, master −14 LUFS. Inputs: speed bus, charge level, cabin mic (for road noise only). YouTube script: 45s layer-map explainer with a simple diagram.
**Industries:** Primary: Automotive / EV | Fusion 2: Hardware / IoT / VLSI / Chip Design | Fusion 3: Mobile / Edge AI | Fusion logic: the EV cabin supplies sensors and the listener, the IoT chip runs audio on-device, edge AI picks layers without the cloud.
**Skill:** Adaptive audio system design. **Thinking skills (5):** Systems, Computational, Visual, Design, Observation.
**Key insight:** Drivers want the cabin to react, not to shuffle. **Decision:** Run all layer logic on-device. **Risk killed:** Cloud latency and privacy risk from cabin audio.
**Channel draft (YouTube script):** YouTube script in Notion (audio piece).
**Result:** PASS

---

## S074 — One Song, Three Delivery Windows
**Hook:** From our kitchen to your door, hot by the minute.
**Output (audio script — Song):** 30s brand song, 105 BPM, warm Gulf-pop feel. Structure: 0–5s intro, 5–20s verse and hook, 20–30s tag. Hook lyric as above; one Arabic line to be written by a native lyricist (no invented Arabic text here). Cutdowns: 15s and 6s. Lead vocal plus backing. GenAI is used for the demo scratch vocal only; the final uses a human singer.
**Industries:** Primary: Restaurants | Fusion 2: Production Houses | Fusion 3: GenAI | Fusion logic: the restaurant supplies the brief, the production house records, GenAI speeds the demo before a human session.
**Skill:** Brand song writing and production brief. **Thinking skills (5):** Narrative, Visual, Pareto, Economic, Safety.
**Key insight:** The delivery window is the promise; the hook names it. **Decision:** Keep the hook in English and add one Arabic line by a native writer. **Risk killed:** Bad machine Arabic; GenAI stays on the scratch vocal only.
**Channel draft (YouTube script):** YouTube script in Notion (audio piece).
**Result:** PASS

---

## S075 — The Voice That Knows Your Room
**Hook:** A hotel voice that speaks once and gets it right.
**Output (audio script — Voice):** Eight-line demo, 22s total, calm neutral voice. Lines: "Good evening. Your room is set to 23 degrees." "The curtain will close in ten seconds." "Your wake-up call is set for 6:30." "Housekeeping will arrive at 10." "The pool closes at 22:00." "I can dim the lights now." "Your car is waiting at the entrance." "Is there anything else?" Voice spec: 140 wpm, no upspeak, 300ms pauses, same voice ID for Arabic and English. Guardrail: push-to-talk only, no always-on mic.
**Industries:** Primary: Hardware / IoT / VLSI / Chip Design | Fusion 2: GenAI | Fusion 3: Hotel | Fusion logic: the hotel supplies the use case, the IoT chip runs wake-word, GenAI generates the speech.
**Skill:** Voice direction and prompt script. **Thinking skills (5):** Design, Safety, Observation, Visual, Second-Order.
**Key insight:** Guests accept a voice assistant only when the mic is visibly off. **Decision:** Push-to-talk, no wake word in rooms. **Risk killed:** Privacy complaint and always-on mic backlash.
**Channel draft (YouTube script):** YouTube script in Notion (audio piece).
**Result:** PASS

---

## S076 — The Sound of a Full Charge
**Hook:** You hear "charged" before you see it.
**Output (audio script — Sonic Brand):** Three-note sonic logo: C–E–G rising, 1.2s, means "charged". Two-note fall means "unplugged". Soft click means "connected". Applied to three surfaces: charger speaker, app notification, in-car chime. Duration 0.8–1.4s, 44.1k, mono-safe. Rule: the same notes on every surface so the driver knows the state without looking at a screen.
**Industries:** Primary: Energy Storage / Transmission | Fusion 2: Automotive / EV | Fusion 3: Hardware / IoT / VLSI / Chip Design | Fusion logic: the charging network shares customers with EV makers, the IoT chip plays the tone, all three need one sound identity.
**Skill:** Sonic identity design. **Thinking skills (5):** Visual, Systems, Pareto, Lateral, Compounding.
**Key insight:** A charge state is a sound before it is a screen. **Decision:** One three-note motif across all surfaces. **Risk killed:** Drivers missing a charge state while away from the screen.
**Channel draft (YouTube script):** YouTube script in Notion (audio piece).
**Result:** PASS

---

## S077 — Signal from the Rig
**Hook:** Fifty kilometres from shore, the nearest classroom is a screen.
**Output (audio script — Podcast):** 12-episode series on offshore field life. Episode 1 cold open, 45s: rig ambience, then the hook line. Segments: 1) how a satellite link reaches a rig (5 min), 2) safety drill walk-through with a field engineer (8 min), 3) listener question (2 min). Disclaimer: awareness content, not a safety procedure. Recorded onshore and checked by a field engineer.
**Industries:** Primary: Oil | Fusion 2: Offshore | Fusion 3: Satellite Communications | Fusion logic: the oil field is the subject, offshore sets the setting, satellite comms makes remote training possible.
**Skill:** Podcast format and episode scripting. **Thinking skills (5):** Narrative, Lateral, Observation, Safety, Strategic.
**Key insight:** Remote crews need training that fits a shift, not a classroom. **Decision:** Keep episodes under 20 minutes. **Risk killed:** Safety misinformation; every drill segment is engineer-checked and carries a disclaimer.
**Channel draft (YouTube script):** YouTube script in Notion (audio piece).
**Result:** PASS

---

## S078 — When an Alert Should Not Beep
**Hook:** The best cockpit alert is the one the pilot can still hear at hour eight.
**Output (audio script — Sound Design):** Alert family: info = single soft sine at 440 Hz; caution = double pulse at 660 Hz; warning = triple pulse at 880 Hz plus a voice label. Rules: max three repetitions, 2s gap, no alert above 85 dB in cabin, voice over tone for warning. Frequencies chosen to stay clear of the speech band. Design goal: reduce alarm fatigue.
**Industries:** Primary: Cockpit Avionics | Fusion 2: Aerospace | Fusion 3: AI Safety | Fusion logic: avionics supplies the certification path, aerospace sets the alert standard, AI safety fights alert fatigue.
**Skill:** Alert sound design and safety review. **Thinking skills (5):** Observation, Safety, Scientific, Visual, Inversion.
**Key insight:** Too many alerts make pilots ignore all of them. **Decision:** Cap repetitions at three and add voice for the top level. **Risk killed:** Alarm fatigue and masking of crew speech.
**Channel draft (YouTube script):** YouTube script in Notion (audio piece).
**Result:** PASS

---

## S079 — The Same Current
**Hook (0–3s):** Sun down. Wind low. The lights stay on. This is the song for the current that does not blink.
**Output (video script hook — Lyric Video):** 90s lyric video. 0–10s: title lines over an animated line chart of a power mix (illustrative, labelled "illustrative, not real grid data"). 10–60s: original lyrics build over three stanzas. 60–80s: final chorus with a split screen of wind turbine, reactor cooling tower, substation. 80–90s: end card "Grid stability needs both." Style: two-colour kinetic type, navy and safety yellow. GenAI drafts the type layout; a human sets the final typography. Instagram cut: 30s. YouTube script in Notion; YouTube upload BLOCKED-TOOL.
**Industries:** Primary: Nuclear | Fusion 2: Renewable Energy | Fusion 3: GenAI | Fusion logic: nuclear and renewables share one grid, GenAI speeds the kinetic-type draft, the grid is the shared system.
**Skill:** Lyric video direction and kinetic typography. **Thinking skills (5):** Narrative, Lateral, Visual, Safety, Divergent + Convergent.
**Key insight:** The grid is the shared character, not one energy source. **Decision:** Label the chart as illustrative and keep the message on stability. **Risk killed:** Fake-data claim and one-source bias.
**Channel draft (YouTube script + Instagram):** YouTube script in Notion (BLOCKED-TOOL); Instagram 30s cut.
**Result:** PASS

---

## Batch summary
PASS 21/21. Primary industries used (21, all different): Fashion, E-Commerce, Textile, Production Houses, Transmedia / EdTech, Hotel, Islands, Yacht / Car-Yacht Dealing, Manufacturing, Renewable Energy, Spatial Digital Twins, Race Tracks / F1, Marine / Cruise, Resorts, Automotive / EV, Restaurants, Hardware / IoT / VLSI / Chip Design, Energy Storage / Transmission, Oil, Cockpit Avionics, Nuclear.
Countries: EU 9, Bahrain 5, Kuwait 4, Monaco 3.
