# Surfer GRD Converter

**SurferとQGISをつなぐ、双方向グリッドデータ変換ツール。**

Surfer GRD Converterは、地質調査、地球物理学、地下水解析、環境調査、資源探査などの分野で利用されるSurferとQGISの間で、双方向のデータ交換を効率化するQGISプラグインです。SurferのGRDをGeoTIFFやXYZ/CSVに変換するだけでなく、QGISで作成・加工したラスタをSurfer GRDに変換できます。

QGIS標準機能でもGDALを通じたGRDの読み込みや変換は可能ですが、座標参照系の付与、欠損値処理、出力設定、一括処理などの設定が必要です。本プラグインはこれらを専用Processingツールに集約し、繰り返し作業を簡略化します。フォルダ単位の一括変換では出力名を自動設定し、既存ファイルを上書きせず、個別の失敗後も処理を継続して理由をログに記録します。Surfer本体は変換に不要です。

**Bidirectional grid data exchange between Surfer and QGIS.**

Surfer GRD Converter simplifies grid data exchange between Golden Software Surfer and QGIS, particularly for geology, geophysics, hydrogeology, environmental studies and mineral exploration. Convert Surfer GRD grids to GeoTIFF or XYZ/CSV, and export QGIS raster datasets to supported Surfer GRD formats.

QGIS already supports GRD conversion through GDAL. This plugin brings CRS assignment, Surfer-specific NoData handling, XYZ export and folder-based batch conversion into dedicated Processing tools, reducing repetitive configuration. Batch conversion automatically names outputs, protects existing files from overwriting, continues after individual failures and reports reasons for skipped or failed inputs. Surfer itself is not required.

## Algorithms (Processing provider "Surfer GRD Converter")

1. GRD to GeoTIFF — format auto-detected by magic bytes, CRS
   supplied by the user, blank value as NoData by default.
2. GRD to XYZ (CSV) — grid points as x,y,z; blank rows excluded
   by default.
3. Raster to Surfer GRD — output GSAG or GSBG only.
4. GRD batch to GeoTIFF — a whole folder, per-file success report.

## NoData の扱いと Keep values as-is

NoData handling には次の3つの選択肢がある。いずれも元の有効セルの値は
変えない。

- **Surfer blank value as NoData（既定）**：ブランクセルを NoData として
  宣言する。値は書き換えない。元データが独自の NoData 値（GS7BG の
  ヘッダのブランク値など）を宣言している場合は、その値を引き継ぐ。
- **Remap blank cells to a NoData value**：ブランクセルを指定した
  NoData 値（既定 -9999）に書き換え、その値を NoData として宣言する。
  出力は Float64 になる。
- **Keep values as-is**：元のセル値を別の値へ置換しない。ブランク値は
  生配列にそのまま残る（バイナリ GRD では Float32 丸め後の
  1.701410009187828e+38）。元データの NoData 定義が引き継がれる場合、
  そのセルは欠損扱いのままであり、QGIS の通常の統計から除外される。
  NoData を解除して有効値化する機能ではない。

実装上の注意：Keep values as-is ではコード側で NoData を明示設定しない。
GDAL の Translate が読み込み元のバンドの NoData 宣言を引き継ぐため、
出力 GeoTIFF にも NoData = ブランク値が宣言される。したがって QGIS の
統計ではブランクセルを除いた有効セルだけが集計される（5x5 サンプルでは
最小 0／最大 24、有効 24/25 セル）。「統計の最大が巨大値になること」は
Keep values as-is の合格条件ではない。生配列・NoData宣言・有効セル統計は
分けて確認すること。

### NoData handling and "Keep values as-is"

- **Surfer blank value as NoData (default):** declares blank cells as
  NoData without rewriting values. A source-declared NoData value
  (e.g. a GS7BG header blank value) is carried over when present.
- **Remap blank cells to a NoData value:** rewrites blank cells to the
  given NoData value (default -9999) and declares it. Output is Float64.
- **Keep values as-is:** does not replace original cell values with
  another value. Blank values stay in the raw array as-is (for binary
  GRD, the Float32-rounded 1.701410009187828e+38). When the source's
  NoData definition is carried over, the cell stays missing and is
  excluded from QGIS's normal statistics. This is not a feature to
  un-declare NoData and turn the cell into a valid value.

  Implementation note: keep mode does not set NoData explicitly in code.
  GDAL Translate carries over the source band's NoData declaration, so
  the output GeoTIFF is still declared with NoData = the blank value,
  and QGIS statistics cover only the valid cells (for the 5x5 sample:
  min 0 / max 24, 24 of 25 cells valid). "Statistics max is the huge
  value" is not a pass condition for keep mode. Check the raw array,
  the NoData declaration, and the valid-cell statistics separately.

## 一括変換と既存ファイルの保護

「GRD batch to GeoTIFF」は、出力フォルダに既にあるファイルを
上書きしない。入力ファイルの出力名（拡張子を .tif に変えた名前）が
出力フォルダに既に存在する場合、その入力は変換せず、結果は
「skipped（未変換）」として理由つきで報告される。大文字・小文字の
違いだけの名前も同じファイルとして扱う（Windows のファイル
システムに合わせた判定）。同じ実行の中で複数の入力が同じ出力名に
なる場合は、先行分だけを変換し、後続は失敗として報告する。
1件が失敗しても、残りのファイルの処理は続行する。再実行で
前回の成果物が黙って消えることはない。

### Batch conversion and protection of existing files

"GRD batch to GeoTIFF" never overwrites a file that already exists
in the output folder. If an input's output name (same base name with
a .tif extension) already exists there, that input is not converted
and is reported as "skipped" with the reason. Names differing only
in letter case count as the same file (matching Windows filesystem
behaviour). If several inputs in one run map to the same output
name, only the first is converted and the rest are reported as
failed. One failure does not stop the remaining files. Rerunning a
batch therefore cannot silently destroy earlier results.

## Facts that shape v0.1 (verified against GDAL 3.13.3)

- GSAG = Surfer 6 ASCII (`DSAA`), GSBG = Surfer 6 binary (`DSBB`),
  GS7BG = Surfer 7+ binary (`DSRB`). All use `.grd`, so detection
  is by header, never by extension.
- GRD headers carry only an X/Y range, no CRS. GeoTIFF output
  without a user-supplied CRS is ungeoreferenced.
- Surfer blank value: 1.70141e38.
- Surfer grids are node (point) data; GDAL's raster view is
  cell-based, so round trips can shift the reported extent by
  half a cell.
- GS7BG writing is excluded from v0.1: GDAL writing of it was
  unstable in testing (a small grid came out empty).

## Install (manual, QGIS)

Copy the `surfer_grd_converter/` folder into the QGIS plugins
folder, then enable "Surfer GRD Converter" in Plugin Manager.
The algorithms appear under Processing as "Surfer GRD".

## Test the core (no QGIS needed)

```
python3 tests/test_core.py
```

This generates dummy GSAG/GSBG files under `tests/data/` and
checks detection, GeoTIFF round trip, XYZ row count (24, one
blank excluded), raster-to-GSBG, batch conversion (including
protection of pre-existing outputs and output name collisions),
and the GS7BG-write refusal.

## Status

- v0.1.0 published on GitHub (Release v0.1.0, 2026-11-04).
- v0.1.1 (2026-12-03): first version prepared for the official
  QGIS plugin repository. Changes from v0.1.0:
  - LICENSE bundled inside the plugin package; no longer
    experimental.
  - GS7BG detection fixed: Surfer 7 grids start with "DSRB",
    not "DSRF" (the header tag Id 0x42525344 is stored
    little-endian), so format detection previously failed.
  - GS7BG files whose header blank value differs from the
    Surfer standard are now masked correctly in the default
    GeoTIFF and XYZ outputs (the source dataset's own NoData
    value is respected).
  - Batch conversion no longer aborts on a directory named
    *.grd, detects output name collisions within a run, never
    overwrites pre-existing output files (reported as
    "skipped" with the reason in the Processing log), and
    continues after individual failures.
- Verification: core tests (no QGIS) all pass, including
  regression tests for every fix above. QGIS headless runs
  passed on QGIS 4.2.3 and 3.44.14. An independent inspection
  by ChatGPT (three rounds) and Windows real-machine
  verification by Claude (QGIS 3.44.15, W01-W08 and the batch
  protection / log-display checks) both passed for the
  released package.
- Bug found during verification: binary GRD stores the blank
  value as Float32 (1.701410009187828e+38), so blank detection
  uses a >= 0.99 * BLANK threshold instead of exact equality.
