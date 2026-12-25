# FDC Day 06 | Batch B3b: S051 to S058

Categories: Interactive 6 (S051 S058). 8 pieces. No hero.
Rules: locked 59-industry list (industries-59.md), rotation continues at industry 19, countries rotate Kuwait, Bahrain, Monaco, EU, 5 thinking skills, 2 fused industries with a real shared buyer. No dataset. No fake metric, no fake client, no fake URL.
Channel rule: interactive and game specs -> GitHub + Notion.

---

## S051 | The NPC That Has One Job

**Hook:** A production crew NPC with one job is trusted. One with six jobs is skipped.

**Output (NPC spec | NPC):** A set-assistant NPC for a virtual production stage, no face, no voice. Role: it answers three questions only, call sheet time, stage door, and catering position. State machine: idle, answer, redirect. Behaviour sheet: 40 lines, one per state change, with trigger, animation, and exit condition. Dialogue: 9 lines, 14 words maximum each, plain text, no first person pronouns repeated twice. Patrol volume: 3x3 m box, walk speed 1.1 m/s, no collision with actors. Palette: stage floor #2A2E33, tape yellow #E5B23C, paper #F4F1EA. Test: 20 walk-up runs, pass if 19 of 20 end in under 15 seconds. Copy line: "Three answers. One assistant."

**Industries:** Primary: 19 Production Houses | Fusion 2: 26 Aerodynamics / CFD (shared buyer: the stage owner who buys airflow studies for smoke control) | Fusion 3: 32 Cockpit Avionics (shared buyer: the equipment vendor that supplies stage rigs and cockpit mock panels) | Country: Kuwait

**Skill used:** Single-job NPC. **Thinking skills (5):** Constraint, Systems, Observation, Decision, Inversion.

**Key Insight:** Fewer verbs make a believable helper. **Decision Made:** Three answers, one redirect. **Risk Killed:** An NPC that stalls the shoot.

**MCPs used:** GitHub, Notion.

**Money line:** KWD 380 per NPC.

**Channel:** GitHub + Notion. **Result:** PASS

---

## S052 | The Chatbot Visual That Shows the Wait

**Hook:** A fashion chatbot that shows the wait is trusted more than one that promises speed.

**Output (chatbot visual spec | Chatbot Visual):** A chat interface for a fashion label, text only, no avatar face. Layout: 390x844, header 64px with the label mark, message area, one input bar 56px. States: 5 drawn panels (greeting, size query, stock check, hold placed, handover to human). Waiting state: a plain progress line with a real timestamp, never a spinning dot. Type: 16px body, 24px lead, 8px gap. Palette: chalk #F4F1EA, ink #1C1F22, clay #A8674A, success #2E7D32. Copy lines: "Checking stock. Started 14:02." / "One size left." / "A person will reply by 16:00." Spec delivered as 5 PNG layout boards plus a JSON state map.

**Industries:** Primary: 20 Fashion | Fusion 2: 27 Aerospace (shared buyer: the group that flies a buying team to a runway show) | Fusion 3: 33 Defence Electronics (shared buyer: the label owner who buys secure comms for atelier staff) | Country: Bahrain

**Skill used:** Honest-wait interface design. **Thinking skills (5):** Observation, Constraint, Decision, Second-Order, Inversion.

**Key Insight:** A timestamp does more for trust than a spinner. **Decision Made:** Show start time in the waiting state. **Risk Killed:** A chat that hides how long the buyer waits.

**MCPs used:** GitHub, Notion.

**Money line:** BHD 260 per interface set.

**Channel:** GitHub + Notion. **Result:** PASS

---

## S053 | The Interactive Website With One Door

**Hook:** A textile site with one entry point answers a buyer in one click. A site with ten menus answers nothing.

**Output (interactive website spec | Interactive Website):** A desktop and mobile site for a mill, 1440px and 390px breakpoints, no stock imagery, no faces. Structure: one entry question at full height, "What are you making?", three answers. Each answer opens one page with three sections: yarn count, minimum order, lead time. Interaction rule: no page longer than 1.5 screens. Palette: undyed #EFE9DD, indigo #2B3A55, madder #A8443A, ink #1C1F22. Type: 56px display, 18px body, 1.5 line height. Copy lines: "Three answers to start." / "Yarn count, minimum order, lead time." Build: static HTML, no tracking scripts, load budget 120 KB.

**Industries:** Primary: 21 Textile | Fusion 2: 28 Aviation Communication (shared buyer: the mill that ships sample boxes by air freight) | Fusion 3: 34 Earth Observation / GIS (shared buyer: the grower group that tracks cotton fields and sells to the mill) | Country: Monaco

**Skill used:** One-door site build. **Thinking skills (5):** Constraint, Decision, Observation, Economic, Inversion.

**Key Insight:** One question beats a navigation bar. **Decision Made:** One gate, three answers, three sections. **Risk Killed:** A site that needs a sales call to be useful.

**MCPs used:** GitHub, Notion.

**Money line:** EUR 1,800 per site.

**Channel:** GitHub + Notion. **Result:** PASS

---

## S054 | The Interactive Story That Holds One Drawing

**Hook:** An interactive story about a building holds when one drawing stays on screen the whole way.

**Output (interactive story spec | Interactive Story):** A six-scene interactive story for an architecture practice, 1920x1080, no people. Anchor: one section drawing stays on screen for all six scenes, and only the highlighted layer changes. Scene map: structure, envelope, services, daylight, acoustics, cost. Each scene has one caption, 20 words maximum, and one hotspot with a 44px marker. Control: arrow keys, no scroll jacking. Palette: drawing cream #F4F1EA, line ink #1C1F22, highlight #C3552F, grid grey #C9C4B8. Copy lines: "One drawing. Six layers." Spec delivered as a scene table plus a layer order list, ready for a front end build.

**Industries:** Primary: 22 Civil Architecture / Engineering | Fusion 2: 29 Surveillance / Flight Tracking (shared buyer: the developer that buys site cameras and the structure design) | Fusion 3: 35 Space / Mission Control (shared buyer: the campus owner who runs a control room and a build programme) | Country: EU

**Skill used:** Anchored-layer storytelling. **Thinking skills (5):** Systems, Constraint, Decision, Observation, Abstraction.

**Key Insight:** A fixed anchor makes six scenes read as one idea. **Decision Made:** Keep the drawing, change the layer. **Risk Killed:** A story that asks the buyer to remember where they were.

**MCPs used:** GitHub, Notion.

**Money line:** EUR 950 per story.

**Channel:** GitHub + Notion. **Result:** PASS

---

## S055 | The AR Filter That Measures the Gap

**Hook:** An AR filter that measures a gap is a tool. A filter that changes a face is a toy.

**Output (AR filter spec | AR Filter):** A gap-measuring filter for a shop fitter, rear camera, no face. Function: tap two points, read the distance in millimetres, save the reading to a list. Frames: 3 UI screens, calibration, measure, list. Accuracy note: the filter reports its own error margin on screen, never a bare number. UI: 72px tap target, 20px label, dark text on light chip. Palette: chip #F4F1EA, text #1C1F22, measure line #2E7D32, warning #C0392B. Copy lines: "Two points. One measurement." / "Error margin shown." Limits: works from 300 mm to 3000 mm. Delivered as a written spec with screen states and a test sheet of five known gaps.

**Industries:** Primary: 23 Manufacturing | Fusion 2: 30 Air Traffic Management (shared buyer: the factory that runs a yard scheduler and buys fit-out) | Fusion 3: 36 Cosmic Radiation (shared buyer: the plant that buys radiation-hardened sensors and the filter build) | Country: Kuwait

**Skill used:** Measurement filter, no face. **Thinking skills (5):** Constraint, Decision, Safety, Observation, Probabilistic.

**Key Insight:** Showing the error margin makes the tool usable on site. **Decision Made:** Report error, not a single number. **Risk Killed:** A measurement tool that gets blamed for a bad fit.

**MCPs used:** GitHub, Notion.

**Money line:** KWD 400 per filter spec.

**Channel:** GitHub + Notion. **Result:** PASS

---

## S056 | The VR Concept That Fits a Real Cabin

**Hook:** A VR concept that ignores real cabin dimensions is a game level with a steering wheel.

**Output (VR concept spec | VR Concept):** A cabin review concept for an EV studio, 90 fps target, seated scale 1:1. Scene: one cabin shell at true dimensions, 3.2 m length, 1.9 m width, 1.2 m height, with four material variants. Interaction: gaze plus one button, no teleport (teleport breaks scale judgement). Lighting: one HDRI at 4000x2000, one area light. Assets: dashboard, seat, console, all under 60k triangles each. Palette: shell grey #B8BEC4, stitch tan #8B5E3C, screen dark #12212E, accent #4FC3F7. Review output: 5 preset viewpoints matching the studio's clay model angles. Copy line: "True scale. Four trims."

**Industries:** Primary: 24 Automotive / EV | Fusion 2: 31 UAV / Drone / Robotics (shared buyer: the plant that buys lidar rigs for both drone and car testing) | Fusion 3: 37 Radar Systems (shared buyer: the tier-one supplier that sells radar modules into both programmes) | Country: Bahrain

**Skill used:** True-scale VR review. **Thinking skills (5):** Constraint, Decision, Observation, Systems, Trade-off.

**Key Insight:** Scale is the whole product in a VR review. **Decision Made:** No teleport, true dimensions, five fixed views. **Risk Killed:** A concept that approves a cabin nobody can sit in.

**MCPs used:** GitHub, Notion.

**Money line:** BHD 1,100 per concept.

**Channel:** GitHub + Notion. **Result:** PASS

---

## S057 | The Prototype That Fails on Purpose

**Hook:** A prototype that never fails in a demo fails in the first week of use.

**Output (interactive prototype spec | Interactive Prototype):** A clickable prototype for an aircraft design tool, 1280x800, 6 screens, built to fail on purpose in two places. Screens: part list, material pick, load case, result, warning, export. Failure 1: pick a material outside the allowed envelope and the load case screen refuses, with a plain reason. Failure 2: export with a missing tolerance and the export blocks, with the field named. Palette: bench white #F4F1EA, ink #1C1F22, allowed green #2E7D32, block red #C0392B, blue #2B3A55. Type: 14px data, 34px titles. Copy lines: "Two blocks. Both explained." Test sheet: 10 tasks, pass if a new user completes 8 without help.

**Industries:** Primary: 25 Aircraft Design / CAD | Fusion 2: 32 Cockpit Avionics (shared buyer: the airframer that buys both design seats and avionics benches) | Fusion 3: 38 Satellite Communications (shared buyer: the operator that designs bus structures and buys ground links) | Country: Monaco

**Skill used:** Prototype with designed failure. **Thinking skills (5):** Safety, Decision, Constraint, Probabilistic, Inversion.

**Key Insight:** A visible block teaches the rule faster than a manual. **Decision Made:** Build two blocks with reasons. **Risk Killed:** A prototype that looks ready and is not.

**MCPs used:** GitHub, Notion.

**Money line:** EUR 1,400 per prototype.

**Channel:** GitHub + Notion. **Result:** PASS

---

## S058 | The Gamified Tool That Scores the Weld

**Hook:** A gamified tool that scores the weld is training. One that scores the click is a toy.

**Output (gamified spec | Gamified):** A scoring tool for a wind tunnel technician course, 1280x800, one lesson, 8 tasks. Score model: each task has 3 checks, each check is pass or fail with a reason, and the total is checks passed out of 24. No points, no badges, no leaderboard. Progression: task 1 to 8 unlock only when the prior task reaches 2 of 3 checks. Feedback: one line per failed check, naming the measurement and the limit. Palette: tunnel grey #3C4147, air blue #4FC3F7, pass green #2E7D32, fail red #C0392B. Copy lines: "24 checks. 8 tasks." Data out: a single CSV row per run. Test: one technician, 3 runs, check the CSV.

**Industries:** Primary: 26 Aerodynamics / CFD | Fusion 2: 33 Defence Electronics (shared buyer: the test house that buys both tunnel time and hardened sensors) | Fusion 3: 39 Telecommunication (shared buyer: the operator that needs both airflow and link budgets for a mast) | Country: EU

**Skill used:** Check-based scoring, no badges. **Thinking skills (5):** Constraint, Decision, Observation, Systems, Second-Order.

**Key Insight:** Checks with reasons teach faster than scores. **Decision Made:** 24 checks, no points. **Risk Killed:** A training tool that trains the wrong habit.

**MCPs used:** GitHub, Notion.

**Money line:** EUR 1,100 per tool.

**Channel:** GitHub + Notion. **Result:** PASS
