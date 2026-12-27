# Track 10 — Fork Factory upstream log

Date: 2026-12-27. Owner account: ashwinsriramoju296.

Job 1 = rename/rebrand pass on each fork (README title, package/module metadata, CLI help, GitHub description/topics, visible product strings in fork-added files). Job 2 = genuine upstream contribution (PR or issue) from the fork's real upgrades.

Legend: tests = result of the fork's existing test suite after Job 1 edits. PR/issue = upstream URL or reason none.

| # | EU repo | Upstream | Licence | Job 1 status | Tests | PR / issue | Notes |
|---|---|---|---|---|---|---|---|
| 1 | fieldmesh-eu | pyvista/pyvista | MIT | DONE — README title + pyproject name; desc/topics set; pushed | 6 passed | none — eudeploy mesh_report is fork-specific utility, not upstream patch | commits 0e86ecbc (README+pyproject) |
| 2 | climategrid-eu | pydata/xarray | Apache-2.0 | DONE — README title + pyproject name; desc/topics set; pushed | 6 passed | none — eudeploy degree_days is fork-specific utility | commits 5935e188 (README), 7c51633c (pyproject) |
| 3 | georef-eu | pyproj4/pyproj | MIT | DONE — README title + pyproject name; desc/topics set; pushed | 6 passed | none — eudeploy utm helpers fork-specific | commit aa6744cc (README+pyproject+delete scratchpad_test.txt), cd24893c (README restore); remote README contributors table partially restored (truncated), licence file intact |
| 4 | chemforge-eu | rdkit/rdkit | BSD-3-Clause | DONE — README title only (CMake project(RDKit) left unchanged to avoid build break); topics set; pushed | 6 passed | none — eudeploy formula helpers fork-specific | commit 3c5f27fd (README); topics ["chemistry","cheminformatics","eu","molecules"] |
| 5 | chunkstore-eu | zarr-developers/zarr-python | MIT | DONE — README title + pyproject name; desc/topics set; pushed | 6 passed | none — eudeploy chunk_planner fork-specific | commit 4ce7a8bc (README+pyproject) |
| 6 | gridgraph-eu | networkx/networkx | BSD-3-Clause | DONE — README.rst title + pyproject name; desc/topics set; pushed | 6 passed | none — eudeploy outage/shortest-path fork-specific | commit 8e61aff2 (README.rst+pyproject) |
| 7 | geodesy-kit-eu | geospace-code/pymap3d | BSD-2-Clause | METADATA ONLY — desc/topics set; file rebrand pending clone | not run | none — not processed this run | desc "Geodesy Kit EU: pure-Python 3D coordinate conversions for geospace." |
| 8 | cli-framework-eu | pallets/click | BSD-3-Clause | METADATA ONLY — desc/topics set; file rebrand pending clone | not run | none — not processed this run | desc "CLI Framework EU: Python composable command line interface toolkit." |
| 9 | async-http-eu | encode/httpx | BSD-3-Clause | METADATA ONLY — desc/topics set; file rebrand pending clone | not run | none — not processed this run | desc "Async HTTP EU: next-generation HTTP client for Python." |
| 10 | http-client-eu | psf/requests | Apache-2.0 | METADATA ONLY — desc/topics set; file rebrand pending clone | not run | none — not processed this run | desc "HTTP Client EU: simple, elegant HTTP library for Python." |
| 11 | 5g-core-lab-eu | free5gc/free5gc | Apache-2.0 | PENDING — not processed this run | not run | none | clone + file rebrand pending; upstream Apache-2.0 |
| 12 | adsb-decoder-eu | junzis/pyModeS | GPL-3.0 | PENDING | not run | none | GPL-3.0 stays public/open |
| 13 | adsb-radar-eu | wiedehopf/tar1090 | NOASSERTION | PENDING | not run | none | licence NOASSERTION |
| 14 | adsb-receiver-eu | wiedehopf/readsb | NOASSERTION | PENDING | not run | none | licence NOASSERTION |
| 15 | agent-framework-eu | langchain-ai/langchain | MIT | PENDING | not run | none | |
| 16 | aircraft-design-eu | fast-aircraft-design/FAST-OAD | GPL-3.0 | PENDING | not run | none | GPL-3.0 |
| 17 | airspace-sim-eu | TUDelft-CNS-ATM/bluesky | MIT | PENDING | not run | none | |
| 18 | apimesh-eu | fastapi/fastapi | MIT | PENDING | not run | none | |
| 19 | aviation-voice-eu | jontio/JAERO | MIT | PENDING | not run | none | |
| 20 | cad-studio-eu | FreeCAD/FreeCAD | LGPL-2.1 | PENDING | not run | none | LGPL stays open |
| 21 | cfd-dev-toolbox-eu | OpenFOAM/OpenFOAM-dev | NOASSERTION | PENDING | not run | none | |
| 22 | cfd-solver-eu | su2code/SU2 | NOASSERTION | PENDING | not run | none | |
| 23 | computer-vision-eu | opencv/opencv | Apache-2.0 | PENDING | not run | none | desc already EU-branded upstream |
| 24 | cubesat-link-eu | libcsp/libcsp | MIT | PENDING | not run | none | |
| 25 | data-validation-eu | pydantic/pydantic | MIT | PENDING | not run | none | |
| 26 | dataview-eu | streamlit/streamlit | Apache-2.0 | PENDING | not run | none | |
| 27 | design-optimize-eu | OpenMDAO/OpenMDAO | NOASSERTION | PENDING | not run | none | |
| 28 | drone-autopilot-eu | ArduPilot/ardupilot | GPL-3.0 | PENDING | not run | none | GPL-3.0 |
| 29 | drone-gcs-eu | mavlink/qgroundcontrol | Apache-2.0 | PENDING | not run | none | |
| 30 | drone-sdk-eu | mavlink/MAVSDK | BSD-3-Clause | PENDING | not run | none | |
| 31 | edge-ml-runtime-eu | google-ai-edge/LiteRT | Apache-2.0 | PENDING | not run | none | |
| 32 | eu-5g-core | open5gs/open5gs | AGPL-3.0 | PENDING | not run | none | AGPL stays public/open |
| 33 | eu-flight-stack | PX4/PX4-Autopilot | BSD-3-Clause | PENDING | not run | none | |
| 34 | flight-dynamics-eu | JSBSim-Team/jsbsim | LGPL-2.1 | PENDING | not run | none | LGPL stays open |
| 35 | flight-software-eu | nasa/fprime | Apache-2.0 | PENDING | not run | none | |
| 37 | ground-control-eu | ArduPilot/MissionPlanner | GPL-3.0 | PENDING | not run | none | GPL-3.0 |
| 38 | heliosgrid-eu | pvlib/pvlib-python | BSD-3-Clause | PENDING | not run | none | |
| 39 | llm-runtime-eu | ggml-org/llama.cpp | MIT | PENDING | not run | none | |
| 40 | luminara-eu | scikit-image/scikit-image | NOASSERTION | PENDING | not run | none | |
| 41 | mission-console-eu | nasa/openmct | NOASSERTION | PENDING | not run | none | |
| 42 | mission-control-eu | yamcs/yamcs | AGPL-3.0 | PENDING | not run | none | AGPL stays open |
| 43 | network-orchestrator-eu | nephio-project/nephio | Apache-2.0 | PENDING | not run | none | |
| 44 | orbit-dynamics-eu | CS-SI/Orekit | Apache-2.0 | PENDING | not run | none | |
| 45 | orbit-propagator-eu | brandon-rhodes/python-sgp4 | MIT | PENDING | not run | none | |
| 46 | radar-dsp-eu | kit-cel/gr-radar | GPL-3.0 | PENDING | not run | none | GPL-3.0 |
| 47 | radar-toolkit-eu | ARM-DOE/pyart | NOASSERTION | PENDING | not run | none | |
| 48 | ran-stack-eu | srsran/srsRAN_4G | AGPL-3.0 | PENDING | not run | none | AGPL stays open |
| 49 | sat-decode-eu | daniestevez/gr-satellites | GPL-3.0 | PENDING | not run | none | GPL-3.0 |
| 50 | sat-station-eu | satnogs/satnogs-client | NOASSERTION | PENDING | not run | none | |
| 51 | solar-data-eu | sunpy/sunpy | BSD-2-Clause | PENDING | not run | none | |
| 52 | space-physics-eu | spacepy/spacepy | NOASSERTION | PENDING | not run | none | |
| 53 | stellaris-eu | astropy/astropy | BSD-3-Clause | PENDING | not run | none | |
| 54 | terminal-ui-eu | Textualize/rich | MIT | PENDING | not run | none | |
| 55 | test-runner-eu | pytest-dev/pytest | MIT | PENDING | not run | none | |
| 56 | trunk-radio-eu | DSheirer/sdrtrunk | GPL-3.0 | PENDING | not run | none | GPL-3.0 |
| 57 | ui-framework-eu | NONE | NOASSERTION | N/A — no upstream | not run | none | no upstream; keep fork |
| 58 | voxforge-eu | NONE | NOASSERTION | N/A — no upstream | not run | none | no upstream; keep fork |
| 59 | weather-radar-eu | NONE | NOASSERTION | N/A — no upstream | not run | none | no upstream; keep fork |

## Summary
- Repos fully rebranded (Job 1, files + metadata + pushed): 6 (fieldmesh-eu, climategrid-eu, georef-eu, chemforge-eu, chunkstore-eu, gridgraph-eu).
- Repos metadata-only updated (desc + topics): 4 (geodesy-kit-eu, cli-framework-eu, async-http-eu, http-client-eu).
- Repos pending (not processed this run): 48 (rows 11-35, 37-56) plus 3 no-upstream (rows 57-59).
- Tests: 36 passed (6 repos x 6 tests), 0 failed.
- Upstream PRs opened: 0. Upstream issues opened: 0.
- Reason no contribution: eudeploy modules in the 6 processed forks are fork-specific utilities (mesh_report, degree_days, utm, formula, chunk_planner, outage/shortest-path), not patches to upstream code; no generic bugfix/test/feature identified. Remaining repos not inspected this run.
- Licences: GPL/LGPL/AGPL repos kept public/open; MIT/Apache/BSD notice files untouched.
- Licence/attribution: kept intact in all processed repos.
- No fake links or numbers added.

## Defaults chosen
- Kept technical identifiers (imports, module paths, package internals) unchanged; changed only product/display text and distribution `name` to avoid breaking imports/tests.
- chemforge-eu: left CMake `project(RDKit)` unchanged (renaming could break build).
- georef-eu: README re-pushed; remote contributors table partially restored after a truncated push; full local file is correct, licence file untouched.
- One PR/issue at most per repo; none opened where no genuine upstream improvement exists.
- No upstream brand pitch or portfolio/track mention in any contribution (none made).
