# 確定公開説明文 / Approved public description

2026-12-03 利用者承認。開発思想の根拠は [product-rationale.md](product-rationale.md)。

## description
SurferとQGISをつなぐ、双方向グリッドデータ変換ツール — Bidirectional grid data exchange between Surfer and QGIS

## about — 日本語

Surfer GRD Converterは、SurferとQGISの間で双方向のグリッドデータ交換を効率化するQGISプラグインです。

地質調査、地球物理学、地下水解析、環境調査、資源探査などの分野において、Surferで作成されたグリッドデータをQGISに取り込み、他の地理空間情報との重ね合わせや空間解析に活用できます。また、QGISで作成・加工したラスタデータをSurfer GRD形式で出力し、Surferでの解析や可視化に利用することもできます。

SurferとQGISそれぞれの特長を生かし、既存のデータ資産や解析環境を相互に活用できることが、本プラグインの目的です。

QGISはGDALを通じてGRD形式の読み込みや変換に対応しています。本プラグインは、座標参照系の付与、Surfer固有の欠損値処理、XYZ形式への出力、フォルダ単位の一括変換などを専用のProcessingツールに集約し、日常的な変換作業を簡素化します。

**主な機能**

- GRD to GeoTIFF：Surfer GRDからGeoTIFFへの変換
- GRD to XYZ (CSV)：グリッドデータの座標付き数値データへの変換
- Raster to Surfer GRD：QGISラスタデータからSurfer GRDへの変換
- GRD batch to GeoTIFF：フォルダ単位の一括変換

Surfer 6 ASCII（GSAG）およびSurfer 6 Binary（GSBG）の読み込み・書き出し、Surfer 7 Binary（GS7BG）の読み込みに対応しています。

GRD形式は座標参照系の情報を持たないため、必要に応じて利用者が座標参照系を指定します。座標参照系の付与は再投影とは異なります。

一括変換では出力ファイル名を自動設定し、既存ファイルの上書きを防止します。個別の変換に失敗した場合も残りの処理を継続し、未変換や失敗の理由をログに記録します。

変換処理にSurfer本体は必要ありません。

詳細な仕様および利用方法はGitHubリポジトリをご参照ください。

## about — English

Surfer GRD Converter is a QGIS plugin that simplifies bidirectional grid data exchange between Surfer and QGIS.

Designed for applications in geology, geophysics, hydrogeology, environmental studies and mineral exploration, the plugin enables grids created in Surfer to be imported into QGIS for integration with other geospatial datasets and spatial analysis. Raster datasets created or processed in QGIS can also be exported to Surfer GRD formats for further analysis and visualization in Surfer.

The plugin aims to connect the complementary capabilities of Surfer and QGIS, making existing datasets and analytical workflows more accessible across both environments.

QGIS already supports GRD reading and conversion through GDAL. This plugin consolidates CRS assignment, Surfer-specific NoData handling, XYZ export and folder-based batch conversion into dedicated Processing tools, simplifying routine conversion workflows.

**Main features**

- GRD to GeoTIFF: Convert Surfer GRD grids to GeoTIFF.
- GRD to XYZ (CSV): Export grid data as coordinate-value records.
- Raster to Surfer GRD: Convert QGIS raster datasets to Surfer GRD.
- GRD batch to GeoTIFF: Convert multiple GRD files in a folder.

Supported formats include Surfer 6 ASCII (GSAG) and Surfer 6 Binary (GSBG) for reading and writing, and Surfer 7 Binary (GS7BG) for reading only.

GRD files do not contain coordinate reference system information. Users can assign the appropriate CRS when required. CRS assignment does not perform reprojection.

Batch conversion automatically names output files, protects existing files from overwriting, continues processing after individual failures, and logs the reasons for skipped or failed inputs.

Surfer itself is not required for conversion.

For detailed specifications and usage information, please refer to the GitHub repository.

## 適用条件
公式要件と表示仕様を事前確認し、意味を変えない範囲でmetadataの書式を調整する。コードは変更しない。未承認版の差し替え可否を確認し、既承認の場合は同版を置換しない。最終ZIPの公式提出適合ゲート、タグ・Release・提出ZIPの整合、日英表示を確認する。
