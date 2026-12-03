# Changelog

## 0.1.1 - 2026-12-03 (portal submission fixes; prepared 2026-11-27, released 2026-12-03)
- description／about を確定した公開説明文（日英、docs/public-description.md）に差し替え
- metadata に homepage（GitHub リポジトリ URL）を追加（ポータルの検証で必須だった）
- パッケージ内にLICENSEを同梱し、metadata の experimental を False に変更
- Qt6 enum のスコープ化（Behavior.File/Folder、Type.Double）
- Surfer 7（GS7BG）のマジックを DSRF から正しい DSRB へ修正（形式判定が None になっていた）
- GS7BGのヘッダーブランク値がSurfer標準と異なる場合も、既定のGeoTIFF／XYZで欠損として扱うよう、元データのNoDataを尊重する形に修正
- 一括変換：*.grd という名前のフォルダで全体が中断しないよう修正し、出力名の衝突を検出して黙示上書きをやめた
- 一括変換：出力フォルダに既にある同名ファイルは上書きせず、未変換（skipped）として理由つきで報告するよう修正
- 一括変換：QGISの処理ログにも、ファイルごとの状態に加えて理由（既存ファイル保護・出力名衝突など）を表示するよう修正（rev2では理由がコアの戻り値にのみ入っていた）（大文字小文字を区別しない判定。再検査で「既存GeoTIFFの保護」が未達とされた件への対応）


## 0.1.0 - 2026-10-28
- 初版（骨組み）
- Processingアルゴリズム4本: GRD→GeoTIFF / GRD→XYZ(CSV) / ラスタ→Surfer GRD / GRD一括→GeoTIFF
- QGIS非依存コア（GDAL+numpy）: GRD形式判別（DSAA/DSBB/DSRB）、ブランク値 1.70141e38 の扱い
- GS7BG（Surfer 7以降バイナリ）の書き出しはGDAL実測で不安定なため v0.1 では提供しない（読み取り→変換は対象）
