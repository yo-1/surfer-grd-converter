# Surfer GRD Converter v0.1.0 - Portal pre-submission checks (implementer self-check)

Date: 2026-11-27 (JST)
Checked ZIP: dist/surfer_grd_converter-0.1.0.zip
Size: 20,803 bytes, 11 files
SHA-256: 978852cf037def752069792bfb8afa88bd1d7657d57ef8063efae92c231e128b

Note: this ZIP differs from the GitHub Release v0.1.0 asset
(old SHA-256 b7c62c937a207f75f9398fce727dae6d39f0f4c8c5a32d1c02c24dd6085553db)
because of the blocker fixes below. Before portal upload, align the
GitHub release asset with this ZIP (replace asset or bump version) -
decision pending.

## Blocker fixes applied (2026-11-27, user confirmed yo-1 identity)
- Added LICENSE inside the package folder (byte-identical to repo root LICENSE).
- metadata: experimental=True -> experimental=False (formal release).
- Qt6 enum scoping (portal pattern set):
  - QgsProcessingParameterFile.Folder -> QgsProcessingParameterFile.Behavior.Folder
  - QgsProcessingParameterFile.File -> QgsProcessingParameterFile.Behavior.File (2 sites)
  - QgsProcessingParameterNumber.Double -> QgsProcessingParameterNumber.Type.Double

## Results (all on the extracted final ZIP)
- Bandit (all severities): 0 findings (Low 0 / Medium 0 / High 0), 372 LOC
- detect-secrets scan --all-files (outside git): plugin 0 findings;
  canary file detected (AWS Access Key / Secret Keyword) - scan valid
- 40-hex commit-hash literal grep: 0
- Real-name / personal grep (yoichi, wada, real name, so-net, gmail, employer): 0 hits
- Qt6 unscoped enum broad grep (portal pattern set incl. QgsProcessing,
  QgsProperty, QDialogButtonBox, Qgis levels, QEvent, Qt, exec_, QVariant): 0 hits
- flake8 --select=F: 0
- metadata strict parse: OK - name=Surfer GRD Converter, version=0.1.0,
  qgisMinimumVersion=3.34, qgisMaximumVersion=3.99, author=yo-1,
  email=yo-1@geographic-information.net, experimental=False,
  icon=icon.png present (PNG 64x64), category=Raster
- LICENSE in package: byte-identical to repository root LICENSE
- Core tests (no QGIS): all passed
- QGIS headless load + all 4 algorithms end-to-end:
  - QGIS 4.2.3 (Qt6, conda geo env): PASSED
  - QGIS 3.44.14 (Qt5, LTR env): PASSED (scoped enums resolve in both)

## Not yet done (unchanged from handover)
- Claude Windows real-machine GUI test: report still not in SurferGRD_AI連絡
- Real user GRD sample check (node-vs-cell handling)
- ChatGPT independent inspection (formal pass/fail is theirs)
- Hub ledger registration of SurferGRD_AI連絡 folder
- GitHub: fixes are local, not committed/pushed; release asset alignment pending
- Portal submission itself: user final decision

Status wording: portal-equivalent checks passed (implementer self-check).
This is not a guarantee of official approval.
