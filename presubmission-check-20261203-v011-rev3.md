# Surfer GRD Converter v0.1.1 (rev3) - Pre-submission checks

Date: 2026-12-03 (JST). Implementer self-check.
Checked ZIP: dist/surfer_grd_converter-0.1.1.zip
Size: 21,511 bytes, 11 files
SHA-256: 1dcaf59f967eb9046c17b11750229740e10388e230d3fb747c82eb086a69a288

Revision history of the v0.1.1 candidate (unpublished; version stays
0.1.1 per the coordinator):
- rev1 a752fba5...: failed re-inspection on existing-output
  protection only. Superseded.
- rev2 697b098e...: existing-output protection added. Claude's
  Windows diff verification passed all items (2026-12-03 report).
  One display gap remained: the QGIS log showed only the status,
  not the reason. Superseded by rev3 for that display fix only.
- rev3 (this ZIP): batch algorithm log lines now include the reason
  ("sample.grd: skipped - output sample.tif already exists;
  existing file kept, not overwritten"). Conversion behaviour is
  identical to rev2; core.py is unchanged from rev2.

Results (rerun on the extracted rev3 ZIP / repo code):
- Bandit (all severities): 0 findings
- detect-secrets --all-files: 0; canary detected
- flake8 --select=F: 0; Qt6 broad grep: 0; real-name grep: 0
- metadata: version=0.1.1, 3.34-3.99, author=yo-1,
  email=yo-1@geographic-information.net, experimental=False
- LICENSE byte-identical to repo root
- Core tests: all passed (12 tests)
- Processing-level batch run (headless): log shows status AND
  reason; pre-existing file byte-identical; other inputs convert
- QGIS headless (provider + algorithms): PASSED on QGIS 4.2.3
  and QGIS 3.44.14
