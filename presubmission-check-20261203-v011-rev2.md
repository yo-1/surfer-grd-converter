# Surfer GRD Converter v0.1.1 (rev2) - Pre-submission checks

Date: 2026-12-03 (JST). Implementer self-check.
Checked ZIP: dist/surfer_grd_converter-0.1.1.zip
Size: 21,477 bytes, 11 files
SHA-256: 697b098e919da6834c39581a591ace9f8fc66866d003faf06b26ca8dec8e1c7f

Revision history of the v0.1.1 candidate (not yet published anywhere,
so the version stays 0.1.1 per the coordinator's decision):
- rev1: a752fba56e949bb9a7592b3d90e347f7f07a76c59615b2ea7b55ca927bcf7286
  (passed ChatGPT re-inspection except existing-output protection;
  SUPERSEDED, do not publish)
- rev2: this ZIP. Only change vs rev1: batch conversion never
  overwrites files that already exist in the output folder.

Fix detail (core.py, batch_grd_to_geotiff):
- The output folder's entries are snapshotted (case-insensitively)
  before the run. An input whose output name matches an existing
  entry is not converted; its result status is "skipped" with the
  reason recorded. Statuses are now ok / failed / skipped.
- Intra-run output-name collisions and *.grd directories behave as
  before (failed with reason, batch continues).
- New regression tests: test_batch_preserves_existing_output,
  test_batch_existing_output_case_insensitive. The inspector's exact
  reproduction (valid 2x2 GeoTIFF of 1234s in out/, 5x5 sample.grd
  in in/) now leaves the file byte-identical and reports skipped.
- README gained a JP/EN section documenting the protection spec;
  CHANGELOG 0.1.1 entry updated.

Results (rerun on the extracted rev2 ZIP):
- Bandit (all severities): 0 findings
- detect-secrets --all-files: 0; canary detected
- flake8 --select=F: 0; Qt6 broad grep: 0; real-name grep: 0;
  "DSRF" absent
- metadata strict parse OK (version=0.1.1, 3.34-3.99, author=yo-1,
  email=yo-1@geographic-information.net, experimental=False)
- LICENSE byte-identical to repo root; ZIP core.py == repo core.py
- Core tests: all passed (12 tests incl. 2 new)
- QGIS headless: PASSED on QGIS 4.2.3 (Qt6) and 3.44.14 (Qt5)

Next: ChatGPT re-re-inspection of this ZIP; Claude Windows diff
verification (batch rerun protection); then coordinator's final
judgment, the user's publication approval, GitHub Release and
portal submission with this same ZIP.
