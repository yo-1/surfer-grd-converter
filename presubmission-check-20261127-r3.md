# Surfer GRD Converter - Pre-submission checks r3 (implementer self-check)

Date: 2026-11-27 (JST), revision r3 - supersedes r2
Checked ZIP: dist/surfer_grd_converter-0.1.0.zip
Size: 21,157 bytes, 11 files
SHA-256: 8f7ff8c7d7a27b65efd19f95d135093dccbebfd2eaa95c98af04f79ffc68aec3

## Context
ChatGPT's independent inspection of the r1 ZIP (report
chatgpt-to-muse_20261127-2337, verdict: fix then submit) raised
three blockers. All three are fixed in this revision:
1. GS7BG NoData: default GeoTIFF and XYZ now respect the source
   dataset's own NoData value (GS7BG header BlankValue may differ
   from the Surfer standard 1.70141e38; a 1e30 case was reproduced
   by the inspector and is now a regression test). XYZ also drops
   cells the GDAL mask band marks as NoData.
2. GS7BG magic: DSRF -> DSRB (fixed already in r2).
3. Batch: a directory named *.grd no longer aborts the batch
   (recorded as a per-file failure and processing continues), and
   output name collisions (a.GRD vs a.grd -> a.tif) are detected
   and reported instead of silently overwriting.

Regression tests added: test_gs7bg_custom_blank,
test_batch_skips_directory_and_continues,
test_batch_output_name_collision (plus test_detect_gs7bg from r2).

## Results (rerun from scratch on the extracted r3 ZIP)
- Bandit (all severities): 0 findings
- detect-secrets --all-files (outside git): 0; canary detected
- flake8 --select=F: 0; Qt6 broad grep: 0; 40-hex: 0; real-name: 0
- "DSRF" no longer anywhere in the package
- metadata strict parse: OK (author=yo-1,
  email=yo-1@geographic-information.net, experimental=False)
- LICENSE in package byte-identical to repo root
- Core tests: all passed (10 tests incl. 4 new regression tests)
- QGIS headless (provider + 4 algorithms): PASSED on 4.2.3 and 3.44.14

## Pending decisions / next steps
- Version handling for release: ChatGPT recommends publishing the
  fixed build as v0.1.1 (new release) rather than replacing the
  v0.1.0 asset. User decision pending; a version bump requires a
  rebuild + full recheck of the renamed ZIP.
- QGIS range: metadata is 3.34-3.99. ChatGPT notes this is not a
  blocker for a QGIS 3 submission; extending to QGIS 4 is a
  separate decision. User decision pending.
- Formal re-inspection by ChatGPT on the final ZIP after the above.
- Claude Windows real-machine GUI test in progress (PC prep asked).
