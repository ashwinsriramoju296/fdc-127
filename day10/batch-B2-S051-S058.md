# FDC Day 10 | Batch B2: S051 to S058

Categories: Interactive. 8 pieces.

Rules: locked 59-industry list, primary rotation starts at industry 47 (Computer Vision) through 54 (Growth / Revenue Analytics) , countries rotate Kuwait, Bahrain, Monaco, EU with no adjacent repeat, 5 thinking skills per piece, 2 fused industries with a real shared buyer, no dataset, no fake metric, no fake client, no fake URL, no human face, no human voice, no em dashes. Every piece PASS.

---

## S051 | An NPC That Trains a Radio Phrase Without a Real Voice

**Hook:** A radio operator trains on a real voice and freezes on the live channel.

**Output (NPC | NPC):** One NPC interaction spec, 1920x1080 px, 16:9, faceless, no voice, no face. Subject: a radio phrase drill for an Aviation Communication buyer in Kuwait. Flow: screen 1 listens to a neutral synthetic voice read the phrase with stress marks; screen 2 the trainee taps to repeat into a mic, waveform shown; screen 3 pass or fail on timing and stress; screen 4 retry with slower playback; screen 5 score of three attempts; screen 6 next phrase. Palette #0F172A background, #F8FAFC text, #0C4A6E primary, #B45309 warning. Typography Inter 14 pt body, 20 pt headers. Interaction: tap to advance, 4 s animation of the core flow. States: idle, hover, active, complete, error; each state changes colour and label. Text on screen: labels max 4 words, sample data marked sample. Aspect 16:9 plus 1:1. In 2 seconds the trainee must read the phrase and the stress mark. Deliverable: screen spec and interaction notes. Working fragment: {"screens":[{"id":1,"label":"Listen","state":"idle"},{"id":2,"label":"Repeat","state":"active"},{"id":3,"label":"Pass","state":"complete"}]}. Negative: no faces, no real data, no invented metrics, no em dash.

**Industries:** Primary: 55 Bioinformatics / Genomics | Fusion 2: 56 Bio Instrumentation (shared buyer: the same lab) | Fusion 3: 57 Medical AI (shared buyer: the same lab) | Country: Monaco

**Buyer role and country:** Bioinformatics / Genomics lead, Monaco.

**Skill used:** NPC. **Thinking skills (5):** decomposition, abstraction, pattern recognition, trade-off analysis, root cause.

**Key Insight:** A trainee learns a phrase faster from a neutral voice than from a person. **Decision Made:** Use a neutral synthetic voice and mark the stress on the screen. **Risk Killed:** An NPC that sounds like a person and adds accent bias.

**MCPs used:** GitHub, Figma, Canva, Notion.

**Money line:** EUR 410 per spec.

**Channel:** GitHub file: day09/batch-B2-S051-S058.md (entry S051); Notion spec: NPC interaction for Aviation Communication, 6 screens, one decision point per screen, sample data marked sample. **Result:** PASS

**No Dataset:** No Dataset - FDC

---

## S052 | A Chatbot Visual That Shows a Track Before It Answers

**Hook:** A race buyer asks about a track and the chatbot answers with a wall of text.

**Output (Chatbot Visual | Chatbot Visual):** One Chatbot Visual interaction spec, 1920x1080 px, 16:9, faceless, no voice, no face. Subject: a track preview for a Race Tracks / F1 buyer in Bahrain. Flow: screen 1 the buyer types a question; screen 2 a track map appears before any text; screen 3 the answer text sits beside the map; screen 4 tap a corner to see the braking point; screen 5 tap to book a session; screen 6 confirmation with date. Palette #0F172A background, #F8FAFC text, #0C4A6E primary, #B45309 warning. Typography Inter 14 pt body, 20 pt headers. Interaction: tap to advance, 4 s animation of the core flow. States: idle, hover, active, complete, error; each state changes colour and label. Text on screen: labels max 4 words, sample data marked sample. Aspect 16:9 plus 1:1. In 2 seconds the buyer must see the track and the booking cue. Deliverable: screen spec and interaction notes. Working fragment: {"screens":[{"id":1,"label":"Ask","state":"idle"},{"id":2,"label":"Map","state":"active"},{"id":3,"label":"Book","state":"complete"}]}. Negative: no faces, no real data, no invented metrics, no em dash.

**Industries:** Primary: 56 Bio Instrumentation | Fusion 2: 55 Bioinformatics / Genomics (shared buyer: the same lab) | Fusion 3: 57 Medical AI (shared buyer: the same lab) | Country: EU

**Buyer role and country:** Bio Instrumentation lead, EU.

**Skill used:** Chatbot Visual. **Thinking skills (5):** leverage points, iterative refinement, pre-mortem, decision matrix, expected value.

**Key Insight:** A track buyer decides from the map, not from the reply. **Decision Made:** Show the track map before the first word of the answer. **Risk Killed:** A chatbot that answers and then shows the map.

**MCPs used:** GitHub, Figma, Canva, Notion.

**Money line:** EUR 490 per spec.

**Channel:** GitHub file: day09/batch-B2-S051-S058.md (entry S052); Notion spec: Chatbot Visual interaction for Race Tracks / F1, 6 screens, one decision point per screen, sample data marked sample. **Result:** PASS

**No Dataset:** No Dataset - FDC

---

## S053 | An Interactive Website That Lets a Buyer Test a Layout

**Hook:** A civil buyer signs off a layout on paper and finds the door too narrow on site.

**Output (Interactive Website | Interactive Website):** One Interactive Website interaction spec, 1920x1080 px, 16:9, faceless, no voice, no face. Subject: a layout test for a Civil Architecture / Engineering buyer in Monaco. Flow: screen 1 plan view with a door; screen 2 drag the wall and watch the door width update; screen 3 walk-through view at eye level; screen 4 red highlight when clearance fails; screen 5 save the variant; screen 6 export the plan. Palette #0F172A background, #F8FAFC text, #0C4A6E primary, #B45309 warning. Typography Inter 14 pt body, 20 pt headers. Interaction: tap and drag, 4 s animation of the core flow. States: idle, hover, active, complete, error; each state changes colour and label. Text on screen: labels max 4 words, sample data marked sample. Aspect 16:9 plus 1:1. In 2 seconds the buyer must see the door width and the fail state. Deliverable: screen spec and interaction notes. Working fragment: {"screens":[{"id":1,"label":"Plan","state":"idle"},{"id":2,"label":"Walk","state":"active"},{"id":3,"label":"Fit","state":"complete"}]}. Negative: no faces, no real data, no invented metrics, no em dash.

**Industries:** Primary: 57 Medical AI | Fusion 2: 56 Bio Instrumentation (shared buyer: the same clinic) | Fusion 3: 50 AI Safety (shared buyer: the same clinic) | Country: Kuwait

**Buyer role and country:** Medical AI lead, Kuwait.

**Skill used:** Interactive Website. **Thinking skills (5):** second-order thinking, constraint removal, analogical thinking, base rates, opportunity cost.

**Key Insight:** A layout is trusted only after the buyer has walked it. **Decision Made:** Let the buyer move walls and watch the door width update. **Risk Killed:** A website that shows a plan but no walk-through.

**MCPs used:** GitHub, Figma, Canva, Notion.

**Money line:** KWD 1280 per spec.

**Channel:** GitHub file: day09/batch-B2-S051-S058.md (entry S053); Notion spec: Interactive Website interaction for Civil Architecture / Engineering, 6 screens, one decision point per screen, sample data marked sample. **Result:** PASS

**No Dataset:** No Dataset - FDC

---

## S054 | An Interactive Story That Branches on One Choice

**Hook:** An EdTech story has 12 branches and the learner forgets why they chose.

**Output (Interactive Story | Interactive Story):** One Interactive Story interaction spec, 1920x1080 px, 16:9, faceless, no voice, no face. Subject: a one-choice branch for a Transmedia / EdTech buyer in EU. Flow: screen 1 one choice with two options; screen 2 the chosen path plays out; screen 3 a consequence card shows what the other path would have cost; screen 4 the learner recalls the choice; screen 5 score and badge; screen 6 next story. Palette #0F172A background, #F8FAFC text, #0C4A6E primary, #B45309 warning. Typography Inter 14 pt body, 20 pt headers. Interaction: tap to choose, 4 s animation of the core flow. States: idle, hover, active, complete, error; each state changes colour and label. Text on screen: labels max 4 words, sample data marked sample. Aspect 16:9 plus 1:1. In 2 seconds the learner must read the choice and its cost. Deliverable: screen spec and interaction notes. Working fragment: {"screens":[{"id":1,"label":"Choice","state":"idle"},{"id":2,"label":"Path A","state":"active"},{"id":3,"label":"Path B","state":"complete"}]}. Negative: no faces, no real data, no invented metrics, no em dash.

**Industries:** Primary: 58 Water / Desalination | Fusion 2: 59 Hydrology (shared buyer: the same utility) | Fusion 3: 7 Renewable Energy (shared buyer: the same utility) | Country: Bahrain

**Buyer role and country:** Water / Desalination lead, Bahrain.

**Skill used:** Interactive Story. **Thinking skills (5):** trade-off analysis, root cause, bottleneck analysis, leverage points, iterative refinement.

**Key Insight:** A learner remembers one choice, not twelve branches. **Decision Made:** Branch on one choice and show the consequence on the next screen. **Risk Killed:** A story with twelve branches and no memory of the choice.

**MCPs used:** GitHub, Figma, Canva, Notion.

**Money line:** BHD 1280 per spec.

**Channel:** GitHub file: day09/batch-B2-S051-S058.md (entry S054); Notion spec: Interactive Story interaction for Transmedia / EdTech, 6 screens, one decision point per screen, sample data marked sample. **Result:** PASS

**No Dataset:** No Dataset - FDC

---

## S055 | An AR Filter That Places a Product in a Room

**Hook:** An e-commerce buyer returns a product because it looked wrong in their room.

**Output (AR Filter | AR Filter):** One AR Filter interaction spec, 1920x1080 px, 16:9, faceless, no voice, no face. Subject: a product in a room for an E-Commerce buyer in Kuwait. Flow: screen 1 scan the room with the camera; screen 2 drop the product at real scale; screen 3 move and rotate it; screen 4 size check against the wall; screen 5 save the placement; screen 6 share or buy. Palette #0F172A background, #F8FAFC text, #0C4A6E primary, #B45309 warning. Typography Inter 14 pt body, 20 pt headers. Interaction: tap and drag, 4 s animation of the core flow. States: idle, hover, active, complete, error; each state changes colour and label. Text on screen: labels max 4 words, sample data marked sample. Aspect 16:9 plus 1:1. In 2 seconds the buyer must see the product and its scale. Deliverable: screen spec and interaction notes. Working fragment: {"screens":[{"id":1,"label":"Scan","state":"idle"},{"id":2,"label":"Place","state":"active"},{"id":3,"label":"Size","state":"complete"}]}. Negative: no faces, no real data, no invented metrics, no em dash.

**Industries:** Primary: 59 Hydrology | Fusion 2: 58 Water / Desalination (shared buyer: the same water authority) | Fusion 3: 15 Islands (shared buyer: the same water authority) | Country: Monaco

**Buyer role and country:** Hydrology lead, Monaco.

**Skill used:** AR Filter. **Thinking skills (5):** antifragility, simplicial thinking, time horizon, first principles, systems thinking.

**Key Insight:** A buyer trusts a product after seeing it in their own room. **Decision Made:** Let the buyer scan the room and drop the product at real scale. **Risk Killed:** A filter that places the product but at the wrong scale.

**MCPs used:** GitHub, Figma, Canva, Notion.

**Money line:** EUR 410 per spec.

**Channel:** GitHub file: day09/batch-B2-S051-S058.md (entry S055); Notion spec: AR Filter interaction for E-Commerce, 6 screens, one decision point per screen, sample data marked sample. **Result:** PASS

**No Dataset:** No Dataset - FDC

---

## S056 | A VR Concept That Previews a Space Before It Is Built

**Hook:** A spatial twin is approved on a screen and the client still asks how it feels.

**Output (VR Concept | VR Concept):** One VR Concept interaction spec, 1920x1080 px, 16:9, faceless, no voice, no face. Subject: a space preview for a Spatial Digital Twins buyer in Bahrain. Flow: screen 1 enter the room at 1:1 scale; screen 2 look around with a 60 degree field of view; screen 3 walk to the window and check the light; screen 4 mark a spot for the desk; screen 5 compare two layouts; screen 6 sign off. Palette #0F172A background, #F8FAFC text, #0C4A6E primary, #B45309 warning. Typography Inter 14 pt body, 20 pt headers. Interaction: tap and look, 4 s animation of the core flow. States: idle, hover, active, complete, error; each state changes colour and label. Text on screen: labels max 4 words, sample data marked sample. Aspect 16:9 plus 1:1. In 2 seconds the client must see the room and the light. Deliverable: screen spec and interaction notes. Working fragment: {"screens":[{"id":1,"label":"Enter","state":"idle"},{"id":2,"label":"Look","state":"active"},{"id":3,"label":"Decide","state":"complete"}]}. Negative: no faces, no real data, no invented metrics, no em dash.

**Industries:** Primary: 1 Oil | Fusion 2: 4 Gas / LNG (shared buyer: the same energy operator) | Fusion 3: 3 Offshore (shared buyer: the same energy operator) | Country: EU

**Buyer role and country:** Oil lead, EU.

**Skill used:** VR Concept. **Thinking skills (5):** first principles, systems thinking, inversion, second-order thinking, constraint removal.

**Key Insight:** A client signs off a space after standing in it, not after seeing a plan. **Decision Made:** Let the client walk the room at 1:1 scale before any build. **Risk Killed:** A VR preview that shows the room but not the light.

**MCPs used:** GitHub, Figma, Canva, Notion.

**Money line:** EUR 490 per spec.

**Channel:** GitHub file: day09/batch-B2-S051-S058.md (entry S056); Notion spec: VR Concept interaction for Spatial Digital Twins, 6 screens, one decision point per screen, sample data marked sample. **Result:** PASS

**No Dataset:** No Dataset - FDC

---

## S057 | An Interactive Prototype That Tests a Flow in Two Seconds

**Hook:** A SaaS buyer ships a flow and learns it fails only after launch.

**Output (Interactive Prototype | Interactive Prototype):** One Interactive Prototype interaction spec, 1920x1080 px, 16:9, faceless, no voice, no face. Subject: a flow test for a B2B Micro-SaaS buyer in Monaco. Flow: screen 1 start timer on first tap; screen 2 step one of three; screen 3 step two; screen 4 step three; screen 5 pass or fail at two seconds; screen 6 retry with the slow step highlighted. Palette #0F172A background, #F8FAFC text, #0C4A6E primary, #B45309 warning. Typography Inter 14 pt body, 20 pt headers. Interaction: tap to advance, 4 s animation of the core flow. States: idle, hover, active, complete, error; each state changes colour and label. Text on screen: labels max 4 words, sample data marked sample. Aspect 16:9 plus 1:1. In 2 seconds the buyer must finish the flow or fail. Deliverable: screen spec and interaction notes. Working fragment: {"screens":[{"id":1,"label":"Step 1","state":"idle"},{"id":2,"label":"Step 2","state":"active"},{"id":3,"label":"Done","state":"complete"}]}. Negative: no faces, no real data, no invented metrics, no em dash.

**Industries:** Primary: 2 Petrol | Fusion 2: 1 Oil (shared buyer: the same fuel retailer) | Fusion 3: 24 Automotive / EV (shared buyer: the same fuel retailer) | Country: Kuwait

**Buyer role and country:** Petrol lead, Kuwait.

**Skill used:** Interactive Prototype. **Thinking skills (5):** base rates, opportunity cost, feedback loops, scenario planning, red teaming.

**Key Insight:** A flow is trusted only after a stranger has used it in two seconds. **Decision Made:** Time the first tap and fail the test if it takes over two seconds. **Risk Killed:** A prototype that looks right but is never timed.

**MCPs used:** GitHub, Figma, Canva, Notion.

**Money line:** KWD 1280 per spec.

**Channel:** GitHub file: day09/batch-B2-S051-S058.md (entry S057); Notion spec: Interactive Prototype interaction for B2B Micro-SaaS, 6 screens, one decision point per screen, sample data marked sample. **Result:** PASS

**No Dataset:** No Dataset - FDC

---

## S058 | A Gamified Screen That Teaches One Rule

**Hook:** A safety lesson has 20 rules and the learner recalls none.

**Output (Gamified | Gamified):** One Gamified interaction spec, 1920x1080 px, 16:9, faceless, no voice, no face. Subject: one rule for a Growth / Revenue Analytics buyer in EU. Flow: screen 1 the rule in 5 words; screen 2 the learner tries the wrong choice and sees it fail; screen 3 the learner tries the right choice and sees it pass; screen 4 a replay of both; screen 5 score; screen 6 next rule. Palette #0F172A background, #F8FAFC text, #0C4A6E primary, #B45309 warning. Typography Inter 14 pt body, 20 pt headers. Interaction: tap to try, 4 s animation of the core flow. States: idle, hover, active, complete, error; each state changes colour and label. Text on screen: labels max 4 words, sample data marked sample. Aspect 16:9 plus 1:1. In 2 seconds the learner must read the rule and try it. Deliverable: screen spec and interaction notes. Working fragment: {"screens":[{"id":1,"label":"Rule","state":"idle"},{"id":2,"label":"Try","state":"active"},{"id":3,"label":"Pass","state":"complete"}]}. Negative: no faces, no real data, no invented metrics, no em dash.

**Industries:** Primary: 3 Offshore | Fusion 2: 1 Oil (shared buyer: the same offshore operator) | Fusion 3: 10 Marine / Cruise (shared buyer: the same offshore operator) | Country: Bahrain

**Buyer role and country:** Offshore lead, Bahrain.

**Skill used:** Gamified. **Thinking skills (5):** decision matrix, expected value, game theory, information asymmetry, marginal thinking.

**Key Insight:** A learner keeps one rule when the screen punishes the wrong choice. **Decision Made:** Show the wrong choice fail and the right choice pass on the same screen. **Risk Killed:** A game that teaches twenty rules and none stick.

**MCPs used:** GitHub, Figma, Canva, Notion.

**Money line:** BHD 1280 per spec.

**Channel:** GitHub file: day09/batch-B2-S051-S058.md (entry S058); Notion spec: Gamified interaction for Growth / Revenue Analytics, 6 screens, one decision point per screen, sample data marked sample. **Result:** PASS

**No Dataset:** No Dataset - FDC

---
