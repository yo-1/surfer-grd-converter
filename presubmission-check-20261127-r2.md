# Surfer GRD Converter v0.1.0 - Pre-submission checks r2 (implementer self-check)

Date: 2026-11-27 (JST), revision r2 - supersedes presubmission-check-20261127.md
Checked ZIP: dist/surfer_grd_converter-0.1.0.zip
Size: 20,802 bytes, 11 files
SHA-256: 22da0531ff2fd402cd89d641e509026c3f66d40777048bc2ea25a9d57b7dbf94

## Change in r2: Surfer 7 magic fix (found by Claude's code read, verified by Muse)
- core.py detect_format expected b"DSRF" for GS7BG. That was wrong.
- Primary source: Golden Software official spec (Surfer 7 Grid File Format):
  Header tag Id 0x42525344 is stored as a little-endian long, i.e. the file
  bytes are "DSRB" (the Grid/Data tag Ids likewise read GRID / DATA).
- Empirical: a GS7BG file written by GDAL starts with b"DSRB", and the old
  detect_format returned None for it. After the fix it returns "GS7BG".
- Fix: _MAGIC b"DSRF" -> b"DSRB"; docstring, README.md and CHANGELOG.md
  corrected the same way. Regression test test_detect_gs7bg added to
  tests/test_core.py (asserts GDAL-written GS7BG magic and detection).
- Impact of the bug was limited to format-name display (feedback log and
  batch report field); conversion itself is delegated to GDAL.

## Blocker fixes carried over from r1
- LICENSE added inside the package folder (byte-identical to repo root).
- metadata: experimental=True -> experimental=False.
- Qt6 enum scoping: QgsProcessingParameterFile.Behavior.File (2 sites),
  .Behavior.Folder, QgsProcessingParameterNumber.Type.Double.

## Results (all on the extracted final ZIP, rerun from scratch for r2)
- Bandit (all severities): 0 findings
- detect-secrets scan --all-files (outside git): plugin 0 findings;
  canary detected (AWS Access Key / Secret Keyword) - scan valid
- 40-hex literal grep: 0; "DSRF" no longer anywhere in the package
- Real-name / personal grep: 0 hits
- Qt6 unscoped enum broad grep (portal pattern set): 0 hits
- flake8 --select=F: 0
- metadata strict parse: OK (author=yo-1, email=yo-1@geographic-information.net,
  version=0.1.0, qgis 3.34-3.99, experimental=False, icon PNG 64x64)
- LICENSE in package: byte-identical to repository root LICENSE
- Core tests: all passed, including new test_detect_gs7bg
- QGIS headless load + all 4 algorithms: PASSED on QGIS 4.2.3 (Qt6)
  and QGIS 3.44.14 (Qt5)

## Node/cell check without a user sample (2026-11-27)
The user has no real GRD data, so this was verified with a hand-built
spec-conforming GSAG (nodes at x=100..130 step 10, y=200..220 step 10):
- GDAL geotransform: origin (95, 225), pixel 10 - i.e. GDAL treats the
  header range as node coordinates and expands the extent by half a
  spacing; pixel centres coincide with the nodes.
- Plugin grd_to_xyz output: exactly the 12 node coordinates with the
  correct values and orientation.
- Plugin grd_to_geotiff output: same geotransform (centres = nodes).
Caveat: this is a spec-built file, not a file produced by Surfer itself.

## Still open
- Claude Windows real-machine GUI test (kit contains the pre-fix ZIP;
  W01-W09 do not cover Surfer 7 input, so the GUI scope is unaffected,
  but the tested artifact differs from this candidate by the magic fix)
- ChatGPT independent inspection (on this r2 ZIP)
- Hub ledger registration; GitHub commit/push and release-asset alignment
- Portal submission: user final decision
