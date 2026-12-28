# Track 10 Fork Factory - Day 10 (2026-12-28)

Upgrade day. 6 new forks, each with EU-REBRAND.md, a real code module and a test
pushed to the fork default branch. Licences checked with the GitHub API
(license.spdx_id): MIT, Apache-2.0, MIT, Apache-2.0, LGPL-2.1 (stays open/public), MIT.

| # | EU repo | Upstream | Licence | Change pushed | Tests |
|---|---|---|---|---|---|
| 1 | [aero-craft-eu](https://github.com/ashwinsriramoju296/aero-craft-eu) | peterdsharpe/AeroSandbox | MIT | eudeploy/isa_atmosphere.py + test | 7 passed; upstream geometry subset 3 passed |
| 2 | [uav-link-eu](https://github.com/ashwinsriramoju296/uav-link-eu) | dronekit/dronekit-python | Apache-2.0 | eudeploy/geofence_eu.py + test | 6 passed; upstream unit suite blocked (nose needs imp on Python 3.12) |
| 3 | [orbit-sight-eu](https://github.com/ashwinsriramoju296/orbit-sight-eu) | skyfielders/python-skyfield | MIT | eudeploy/pass_windows.py + test | 7 passed; assay skyfield.tests.test_api 17 passed |
| 4 | [edge-onnx-eu](https://github.com/ashwinsriramoju296/edge-onnx-eu) | onnx/onnx | Apache-2.0 | eudeploy/quant_scale.py + test | 6 passed; repo C++ suite blocked (cmake/protoc missing) |
| 5 | [telecom-codec-eu](https://github.com/ashwinsriramoju296/telecom-codec-eu) | P1sec/pycrate | LGPL-2.1 | eudeploy/plmn_codec.py + test | 6 passed; repo test.py 75 passed, 1 failed, 8 errors |
| 6 | [acars-parse-eu](https://github.com/ashwinsriramoju296/acars-parse-eu) | szpajder/libacars | MIT | eudeploy/euacars_crc.c/.h + test | 6 C tests passed (gcc); CMake suite blocked (cmake missing) |

Sheet rows: master tracker rows 1526-1531; T10 sheet rows 19-24.
Notion: https://app.notion.com/p/Track-10-Fork-Factory-Day-10-2026-12-28-4440f221c72981fca8f9cb91d6f83192
Linear: https://linear.app/sklabs/issue/SKL-134/track-10-fork-factory-day-10-6-eu-forks-upgraded-with-tested-code
Jira: KAN-11 comment 10065. Slack: C0BHUMVR9FH.
Skill applied: ponytail (smallest real change that adds a tested helper per repo).
Upstream PRs this day: none (no genuine bug found in the new repos).
Rich expand_tabs(0) PR: BLOCKED-TOOL (no push credential, payload cap).
