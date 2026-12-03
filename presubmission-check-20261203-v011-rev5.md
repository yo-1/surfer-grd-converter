# Portal-equivalent pre-submission check — Surfer GRD Converter 0.1.1 (rev5, approved description)

- Date: 2026-12-03 (JST)
- Package: `dist/surfer_grd_converter-0.1.1.zip`
- Size: 23,281 bytes, 11 files
- SHA-256: `d35c927e3f896962fe3c4305d7f65f06e98c9aef080524604e832d8a15c57a89`
- Change vs rev4: metadata.txt description/about replaced with the
  user/ChatGPT-approved public description (docs/public-description.md).
  Code unchanged. Format adjustments only: Markdown bold markers
  removed for plain-text rendering, about stored as INI continuation
  lines (UTF-8), description kept to one line (90 chars).

## Results (run on the extracted final ZIP)
- Bandit (all severities): 0 issues
- detect-secrets: 0 findings in plugin files (canary control file
  detected as expected, so the scan is valid)
- flake8 --select=F: 0
- Qt6 unscoped enum patterns: 0 hits
- Real-name grep (yoichi/wada/和田/陽一): 0 hits
- metadata strict parse (configparser): description matches the
  approved text exactly; about round-trips with all JP/EN sections;
  16 keys intact; author=yo-1, email=yo-1@geographic-information.net,
  homepage/tracker/repository valid URLs, experimental=False,
  version 0.1.1, QGIS 3.34–3.99
- LICENSE inside package: identical to repository LICENSE
- Package folder identical to repository surfer_grd_converter/
- Core tests: all passed (12 tests incl. regressions)
- QGIS headless: PASSED on QGIS 4.2.3 (conda env) and QGIS 3.44.14 (LTR env)

Note: passing these portal-equivalent checks does not guarantee
portal approval; the portal runs its own validation and a manual
review.
