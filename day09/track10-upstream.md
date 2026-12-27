# Track 10 — Fork Factory upstream log

Date: 2026-12-27. Owner account: ashwinsriramoju296.

Job 1 = rename/rebrand pass on each fork (README title, package/module metadata, CLI help, GitHub description/topics, visible product strings in fork-added files). Job 2 = genuine upstream contribution (PR or issue) from the fork's real upgrades.

Legend: tests = result of the fork's existing test suite after Job 1 edits. PR/issue = upstream URL or reason none.

| # | EU repo | Upstream | Licence | Job 1 status | Tests | PR / issue | Notes |
|---|---|---|---|---|---|---|---|
| 1 | fieldmesh-eu | pyvista/pyvista | MIT | DONE — README title + pyproject name; desc/topics set; pushed | 6 passed | none — eudeploy mesh_report is fork-specific utility, not upstream patch | commits 0e86ecbc (README+pyproject) |
| 2 | climategrid-eu | pydata/xarray | Apache-2.0 | DONE — README title + pyproject name; desc/topics set; pushed | 6 passed | none — eudeploy degree_days is fork-specific utility | commits 5935e188 (README), 7c51633c (pyproject) |
| 3 | georef-eu | pyproj4/pyproj | MIT | DONE — README title + pyproject name; desc/topics set; pushed | 6 passed | none — eudeploy utm helpers fork-specific | commit aa6744cc (README+pyproject+delete scratchpad_test.txt), cd24893c (README restore); contributors table present in local + remote (38963 bytes); licence file intact |
| 4 | chemforge-eu | rdkit/rdkit | BSD-3-Clause | DONE — README title only (CMake project(RDKit) left unchanged to avoid build break); topics set; pushed | 6 passed | none — eudeploy formula helpers fork-specific | commit 3c5f27fd (README); topics ["chemistry","cheminformatics","eu","molecules"] |
| 5 | chunkstore-eu | zarr-developers/zarr-python | MIT | DONE — README title + pyproject name; desc/topics set; pushed | 6 passed | none — eudeploy chunk_planner fork-specific | commit 4ce7a8bc (README+pyproject) |
| 6 | gridgraph-eu | networkx/networkx | BSD-3-Clause | DONE — README.rst title + pyproject name; desc/topics set; pushed | 6 passed | none — eudeploy outage/shortest-path fork-specific | commit 8e61aff2 (README.rst+pyproject) |
| 7 | geodesy-kit-eu | geospace-code/pymap3d | BSD-2-Clause | METADATA ONLY — desc/topics set; file rebrand pending clone | not run | none — not processed this run | desc "Geodesy Kit EU: pure-Python 3D coordinate conversions for geospace." |
| 8 | cli-framework-eu | pallets/click | BSD-3-Clause | METADATA ONLY — desc/topics set; file rebrand pending clone | not run | none — not processed this run | desc "CLI Framework EU: Python composable command line interface toolkit." |
| 9 | async-http-eu | encode/httpx | BSD-3-Clause | METADATA ONLY — desc/topics set; file rebrand pending clone | not run | none — not processed this run | desc "Async HTTP EU: next-generation HTTP client for Python." |
| 10 | http-client-eu | psf/requests | Apache-2.0 | METADATA ONLY — desc/topics set; file rebrand pending clone | not run | none — not processed this run | desc "HTTP Client EU: simple, elegant HTTP library for Python." |
| 11 | 5g-core-lab-eu | free5gc/free5gc | Apache-2.0 | DONE (metadata) — README title already EU; no package metadata to rename (Go/shell repo); desc/topics set | not run (Go) | none — upstream active, no defect found in quick review | default branch main; topics [5g,core,eu,network] |
| 12 | adsb-decoder-eu | junzis/pyModeS | GPL-3.0 | DONE (metadata + desc) — README title already EU; pyproject name kept as pyModeS (technical identifier; changing breaks version() lookup in __init__); description updated; desc/topics set | 0 passed — 2 collection errors (SyntaxError: _args.py and _tui.py contain non-UTF-8 bytes at byte 343, pre-existing in committed blob; upstream has valid files) | none — upstream tests pass (1428 passed); no defect found | GPL-3.0 stays public/open; kept technical identifiers |
| 13 | adsb-radar-eu | wiedehopf/tar1090 | NOASSERTION | DONE (metadata) — README title already EU (JS/web repo); desc/topics set | not run (JS) | none — upstream active, no defect found | default branch master; topics [ads-b,eu,radar,web] |
| 14 | adsb-receiver-eu | wiedehopf/readsb | NOASSERTION | DONE (metadata) — README title already EU (C repo); desc/topics set | not run (C) | none — upstream active, no defect found | default branch dev; topics [ads-b,decoder,eu,receiver] |
| 15 | agent-framework-eu | langchain-ai/langchain | MIT | METADATA ONLY — desc/topics set; file rebrand pending (large repo, not cloned) | not run | none — upstream very active, no defect found | default branch master; topics [agents,ai,eu,framework] |
| 16 | aircraft-design-eu | fast-aircraft-design/FAST-OAD | GPL-3.0 | DONE — pyproject name FAST-OAD-core -> aircraft-design-eu; README title already EU; pushed | 0 passed — 6 failed (pre-existing plugin factory 'fastoad.geometry.legacy' registration issue in environment) | none — upstream active, no defect found in quick review | commit 064342f3 (pyproject); default branch master; GPL-3.0 |
| 17 | airspace-sim-eu | TUDelft-CNS-ATM/bluesky | MIT | DONE — pyproject name bluesky-simulator -> airspace-sim-eu; README title already EU; pushed | 0 passed — 23 collected, 15 failed + 8 errors (pre-existing env/dependency issues) | none — upstream active, no defect found | commit 919f115a (pyproject); default branch master; topics [airspace,aviation,eu,simulation] |
| 18 | apimesh-eu | fastapi/fastapi | MIT | DONE — pyproject name fastapi -> apimesh-eu; README title added (# ApiMesh EU) and restored full; pushed | 1 passed, 1 failed (env: coverage module missing) | none — upstream very active, no defect found | commit e0580368 (pyproject), cb0685b4 (README restore); default branch master; topics [api,eu,fastapi,python] |
| 19 | aviation-voice-eu | jontio/JAERO | MIT | DONE (metadata) — README title already EU; .pro TARGET=JAERO kept (technical identifier); desc/topics set | not run (C++/Qt) | none — upstream lightly maintained (last push 2024), no clear defect | default branch master; topics [aviation,decoder,eu,satcom] |
| 20 | cad-studio-eu | FreeCAD/FreeCAD | LGPL-2.1 | METADATA ONLY — desc/topics set; file rebrand pending (large repo, not cloned) | not run | none — upstream active, no defect found | default branch main; topics [cad,design,eu,modelling]; LGPL stays open |
| 21 | cfd-dev-toolbox-eu | OpenFOAM/OpenFOAM-dev | NOASSERTION | METADATA ONLY — desc/topics set; file rebrand pending (large repo, not cloned) | not run | none — upstream active, no defect found | default branch master; topics [cfd,dev,eu,toolbox] |
| 22 | cfd-solver-eu | su2code/SU2 | NOASSERTION | METADATA ONLY — desc/topics set; file rebrand pending (large repo, not cloned) | not run | none — upstream active, no defect found | default branch master; topics [cfd,eu,simulation,solver] |
| 23 | computer-vision-eu | opencv/opencv | Apache-2.0 | METADATA ONLY — desc/topics set; file rebrand pending (large repo, not cloned) | not run (C++) | none — upstream active, no defect found | default branch 4.x; topics [computer-vision,eu,opencv,vision] |
| 24 | cubesat-link-eu | libcsp/libcsp | MIT | METADATA ONLY — desc/topics set; file rebrand pending (large repo, not cloned) | not run (C) | none — upstream active, no defect found | default branch develop; topics [cubesat,eu,libcsp,link] |
| 25 | data-validation-eu | pydantic/pydantic | MIT | DONE — pyproject name pydantic -> data-validation-eu; pushed (commit bf42230b); README title left upstream (large repo) | not run (pydantic-core version mismatch: fork requires 2.50.0, installed 2.50.5) | none — upstream very active, no defect found in scope | default branch main; pyproject restored to full 9097 bytes after truncation incident |
| 26 | dataview-eu | streamlit/streamlit | Apache-2.0 | DONE — README title # Streamlit -> # DataView EU; pushed (commit d43ca9e3); pyproject name left upstream (large repo) | not run (streamlit not installed) | none — upstream paused accepting external PRs | default branch develop; README restored to 11036 bytes |
| 27 | design-optimize-eu | OpenMDAO/OpenMDAO | NOASSERTION | DONE — pyproject name openmdao -> design-optimize-eu (local edit, not pushed; metadata-only push deferred) | 0 passed — 6 collection errors (missing optional deps: pyoptsparse, etc.) | none — open Kriging defects already being addressed by active contributors (PRs #3911-#3913); no other small fix identified | default branch ?; openmdao 3.46.0 installed |
| 28 | drone-autopilot-eu | ArduPilot/ardupilot | GPL-3.0 | METADATA ONLY — desc/topics set; file rebrand pending (large repo, not cloned) | not run (C++) | none — upstream active, no defect found | GPL-3.0 stays public/open; default branch master; topics [ardupilot,autopilot,drone,eu] |
| 29 | drone-gcs-eu | mavlink/qgroundcontrol | Apache-2.0 | METADATA ONLY — desc/topics set; file rebrand pending (large repo, not cloned) | not run (C++/Qt) | none — upstream active, no defect found | default branch master; topics [drone,eu,gcs,qgroundcontrol] |
| 30 | drone-sdk-eu | mavlink/MAVSDK | BSD-3-Clause | METADATA ONLY — desc/topics set; file rebrand pending (large repo, not cloned) | not run (C++) | none — upstream active, no defect found | default branch main; topics [drone,eu,mavsdk,sdk] |
| 31 | edge-ml-runtime-eu | google-ai-edge/LiteRT | Apache-2.0 | METADATA ONLY — desc/topics set; file rebrand pending (large repo, not cloned) | not run (C++) | none — upstream active, no defect found | default branch main; topics [edge,eu,ml,runtime] |
| 32 | eu-5g-core | open5gs/open5gs | AGPL-3.0 | METADATA ONLY — desc/topics set; file rebrand pending (large repo, not cloned) | not run (C) | none — upstream active, no defect found | AGPL stays public/open; default branch main; topics [5g,core,eu,open5gs] |
| 33 | eu-flight-stack | PX4/PX4-Autopilot | BSD-3-Clause | METADATA ONLY — desc/topics set; file rebrand pending (large repo, not cloned) | not run (C++) | none — upstream active, no defect found | default branch main; topics [eu,flight,px4,stack] |
| 34 | flight-dynamics-eu | JSBSim-Team/jsbsim | LGPL-2.1 | METADATA ONLY — desc/topics set; file rebrand pending (large repo, not cloned) | not run (C++) | none — upstream active, no defect found | LGPL stays open; default branch master; topics [dynamics,eu,flight,jsbsim] |
| 35 | flight-software-eu | nasa/fprime | Apache-2.0 | FILES — README EU-branded in fork; CMake project(FPrime) left (technical, find_package dependency) | cmake build 100% (F Prime framework); python -m pytest cmake/test/src/test_config.py -> 12 passed in 230s | none — upstream active, no small defect found in this run | default branch devel; licence Apache-2.0 |
| 37 | ground-control-eu | ArduPilot/MissionPlanner | GPL-3.0 | FILES — README EU title + Properties/AssemblyInfo.cs title/product | not run — dotnet not installed (toolchain missing) | none — upstream paused/no defect assessed | GPL-3.0 stays open; default branch master |
| 38 | heliosgrid-eu | pvlib/pvlib-python | BSD-3-Clause | FILES — README title "# HeliosGrid EU" + pyproject name "heliosgrid-eu" | python -m pytest tests -> 1524 passed, 177 skipped, 2 xfailed, 0 failed (exit 0); eu_upgrade 6 passed | PR https://github.com/pvlib/pvlib-python/pull/3064 | BSD-3; upstream PR opened (wvm explicit dt fix + test) |
| 39 | llm-runtime-eu | ggml-org/llama.cpp | MIT | FILES — CMakeLists project("llm-runtime-eu") | cmake build (partial); ctest -> 43 passed, 3 failed (test-tokenizers-ggml-vocabs, test-conversion-fp8, test-kv-cache-scales), 31 Not Run (build interrupted) | none — upstream active, no small defect found in this run | default branch master |
| 40 | luminara-eu | scikit-image/scikit-image | NOASSERTION | FILES — README title "# Luminara EU: ..." + pyproject name "luminara-eu" | not run — python3-dev headers missing (meson build) | none — upstream active, no defect assessed (build blocked) | default branch main |
| 41 | mission-console-eu | nasa/openmct | NOASSERTION | FILES — package.json name "mission-console-eu" (README already EU) | not run — Chrome binary missing for karma | none — upstream active, no defect assessed (build blocked) | default branch master |
| 42 | mission-control-eu | yamcs/yamcs | AGPL-3.0 | FILES — README EU title + pom <name> Mission Control EU | not run — no javac (JRE only); Java build blocked | none — Java build blocked (no javac) | AGPL stays open; default branch master |
| 43 | network-orchestrator-eu | nephio-project/nephio | Apache-2.0 | FILES — README EU title/body + EU-REBRAND.md | go test ./... on krm-functions: vlan-fn/fn, nfdeploy-fn/fn, dnn-fn/fn, gen-configmap-fn/fn, interface-fn/fn, ipam-fn/fn, nad-fn/fn, gen-kustomize-res, lib/* pass | none — no small verifiable defect found in this run | default branch main |
| 44 | orbit-dynamics-eu | CS-SI/Orekit | Apache-2.0 | FILES — README EU title + pom <name> Orbit Dynamics EU | not run — no javac (JRE only); Java build blocked | none — Java build blocked (no javac) | default branch develop |
| 45 | orbit-propagator-eu | brandon-rhodes/python-sgp4 | MIT | FILES — README EU title + pyproject name orbit-propagator-eu | PYTHON_SGP4_COMPILE=never python -m unittest sgp4.tests -> 50 passed (48 + 2 new) | PR https://github.com/brandon-rhodes/python-sgp4/pull/185 | MIT; regression test fails before fix, passes after |
| 46 | radar-dsp-eu | kit-cel/gr-radar | GPL-3.0 | FILES — README EU title + CMake project radar-dsp-eu | not run — GNU Radio not installed | none — gnuradio missing | GPL-3.0 stays open; default branch master |
| 47 | radar-toolkit-eu | ARM-DOE/pyart | NOASSERTION | FILES — README EU title + pyproject name radar-toolkit-eu | tests/core -> 98 passed (Python 3.13.18) | none — no small verifiable defect found in this run | default branch main |
| 48 | ran-stack-eu | srsran/srsRAN_4G | AGPL-3.0 | PENDING — not processed this run | not run | none | AGPL stays open |
| 49 | sat-decode-eu | daniestevez/gr-satellites | GPL-3.0 | PENDING — not processed this run | not run | none | GPL-3.0 |
| 50 | sat-station-eu | satnogs/satnogs-client | NOASSERTION | PENDING — not processed this run | not run | none | |
| 51 | solar-data-eu | sunpy/sunpy | BSD-2-Clause | PENDING — not processed this run | not run | none | |
| 52 | space-physics-eu | spacepy/spacepy | NOASSERTION | PENDING — not processed this run | not run | none | |
| 53 | stellaris-eu | astropy/astropy | BSD-3-Clause | PENDING — not processed this run | not run | none | |
| 54 | terminal-ui-eu | Textualize/rich | MIT | PENDING — not processed this run | not run | none | |
| 55 | test-runner-eu | pytest-dev/pytest | MIT | PENDING — not processed this run | not run | none | |
| 56 | trunk-radio-eu | DSheirer/sdrtrunk | GPL-3.0 | PENDING — not processed this run | not run | none | GPL-3.0 |
| 57 | ui-framework-eu | NONE | NOASSERTION | N/A — no upstream | not run | none | no upstream; keep fork |
| 58 | voxforge-eu | NONE | NOASSERTION | N/A — no upstream | not run | none | no upstream; keep fork |
| 59 | weather-radar-eu | NONE | NOASSERTION | N/A — no upstream | not run | none | no upstream; keep fork |

## Summary (this run — rows 35-41, 6 repos)
- Repos fully rebranded (files edited + pushed to fork default branch): 6 of 6 — flight-software-eu, ground-control-eu, heliosgrid-eu, llm-runtime-eu, luminara-eu, mission-console-eu.
- Tests: heliosgrid-eu `python -m pytest tests` -> 1524 passed, 177 skipped, 2 xfailed, 0 failed (exit 0); eu_upgrade 6 passed. Other 5: not run, concrete toolchain blockers: flight-software-eu and llm-runtime-eu (cmake not installed), ground-control-eu (dotnet not installed), luminara-eu (python3-dev headers missing for meson build), mission-console-eu (Chrome binary missing for karma).
- Upstream PRs opened: 1 — https://github.com/pvlib/pvlib-python/pull/3064 (wvm honors explicit dt for pandas.Series; regression test fails before fix, passes after; 19 passed in tests/test_scaling.py). Earlier duplicate PR #3063 closed as superseded.
- Blocked repos: none blocked on file rebrand; 5 blocked on test execution only (toolchain missing, listed above).
- Remaining rows: 42-56 pending (15 rows) plus 57-59 no-upstream (3 rows). Row 36 is absent from the tracker.
- Licences: GPL-3.0 ground-control-eu stays public/open; licence/attribution files untouched.
- No Sheets, Notion, Linear, Jira or Slack touched.

## Summary (this run — rows 42-47, 6 repos)
- Repos fully rebranded (files edited + pushed to fork default branch): 6 of 6 — mission-control-eu, network-orchestrator-eu, orbit-dynamics-eu, orbit-propagator-eu, radar-dsp-eu, radar-toolkit-eu.
- Tests: orbit-propagator-eu `PYTHON_SGP4_COMPILE=never python -m unittest sgp4.tests` -> 50 passed (48 + 2 new). radar-toolkit-eu `pytest tests/core` -> 98 passed (Python 3.13.18). network-orchestrator-eu `go test ./...` on krm-functions -> multiple ok. mission-control-eu, orbit-dynamics-eu (no javac) and radar-dsp-eu (no GNU Radio) not run — concrete blockers listed.
- Upstream PRs opened: 1 — https://github.com/brandon-rhodes/python-sgp4/pull/185 (export_omm crash on empty/malformed intldesg; regression tests fail before fix, pass after). network-orchestrator-eu and radar-toolkit-eu: no small verifiable defect found in this run.
- Blocked repos: mission-control-eu, orbit-dynamics-eu (no javac), radar-dsp-eu (no GNU Radio) — test execution only.
- Remaining rows: 48-56 pending (9 rows) plus 57-59 no-upstream (3 rows).
- Licences: AGPL-3.0 mission-control-eu and GPL-3.0 radar-dsp-eu stay public/open; licence/attribution files untouched.
- No Sheets, Notion, Linear, Jira or Slack touched.

## Defaults chosen
- Kept technical identifiers (imports, module paths, package internals) unchanged; changed only product/display text and distribution `name` to avoid breaking imports/tests.
- chemforge-eu: left CMake `project(RDKit)` unchanged (renaming could break build).
- aviation-voice-eu: left .pro TARGET=JAERO unchanged (technical identifier).
- adsb-decoder-eu: kept pyproject name "pyModeS" (technical; changing breaks version() lookup); changed description only.
- One PR/issue at most per repo; none opened where no genuine upstream improvement exists.
- No upstream brand pitch or portfolio/track mention in any contribution (none made).
- Large repos (agent-framework, cad-studio, cfd-dev-toolbox, cfd-solver) handled metadata-only; file-level rebrand pending.
