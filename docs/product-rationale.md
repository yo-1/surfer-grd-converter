# Surfer GRD Converter — 開発思想と公開説明の基準 / Product rationale

2026-12-03 — v0.1.1 開発時の統括・利用者協議を整理した設計意図。機能仕様の正本は実装およびREADME。以下は逐語議事録ではなく、公開説明を評価するための整理文書である。

## 1. 開発目的
**SurferとQGISをつなぐ、双方向グリッドデータ変換ツール。**
**Simplifying bidirectional grid data exchange between Surfer and QGIS.**

Surferを使う専門業務とQGISの空間解析・データ管理を相互に接続する。Surferを置き換えることや、GRDという形式を初めてQGISで扱えるようにすることが目的ではない。既存の解析資産を両環境で利用し、必要な変換操作を簡素化することが目的である。特にQGISからSurferへ戻す方向は、単なるインポート支援との差を示す重要な機能である。

## 2. 想定利用者と業務
主対象は地質調査、地球物理学、地下水解析、環境調査、資源探査。例えば地球物理量のグリッド、地下水位・濃度の分布、地質関連の連続面をSurferからQGISへ持ち込み、他の空間情報との重ね合わせや解析に利用する。逆にQGISで作成・加工したラスタを対応するGRD形式でSurferに渡し、既存の解析・可視化業務に利用する。これらは想定用途であり、個々の業務成果や全形式の互換性を保証するものではない。森林・測量に用途を限定しない。

## 3. 既存機能との関係と提供価値
QGIS/GDALには既にGRD読み込み・変換機能がある。本プラグインはその機能を活用し、CRS付与、欠損値処理、XYZ出力、フォルダ単位の変換、出力名管理などを専用Processingアルゴリズムに集約する。価値は新規ファイル形式対応の独占ではなく、反復操作の簡素化と結果の管理である。定量的な時間短縮率は測定していないため主張しない。変換にSurfer本体は不要だが、Surferの解析機能を再現する製品ではない。

## 4. 実務ワークフロー
- Surfer → QGIS: GRD to GeoTIFF、GRD to XYZ (CSV)。地図上での利用、他の空間データとの統合、座標付き数値データの利用。
- QGIS → Surfer: Raster to Surfer GRD。QGISで加工したラスタを対応形式で出力する。逆方向を説明から省略しない。
- 複数ファイル: GRD batch to GeoTIFF。出力名自動設定、既存ファイル保護、大文字小文字を考慮した衝突判定、個別失敗後の継続、理由のログ記録。再実行時の既存成果物保護を重視する。

## 5. 技術的な境界
GSAG (DSAA)・GSBG (DSBB) は読み書き、GS7BG (DSRB) は読み込みのみ。拡張子ではなくヘッダで識別する。GRDのCRSを自動推定しない。CRS指定は座標参照系の付与であり再投影とは異なる。ノードとセルの表現差により往復変換で報告範囲が半セルずれる場合がある。NoDataは元データの定義を尊重し、選択した処理に従う。Keep values as-isはNoData解除ではない。詳細はREADMEを参照。完全な無損失往復、全Surfer形式への書き込み、未測定の性能を宣伝しない。

## 6. 公開説明の編集基準
READMEとQGIS公式ポータルは同じ開発思想を伝える。冒頭で双方向性、次に主対象分野、既存QGIS機能との関係、実務効率化、4機能と重要な制約を説明する。日本語と英語で意味を揃える。技術的詳細はREADMEに委ねてもよいが、誤解を招く省略は避ける。公式ポータルのdescription/aboutは実際の表示と公式要件を確認し、長さ・改行・言語の制約に合わせる。未承認版の差し替え可否は実施前に確認する。

## 7. Review criteria (English)
The plugin connects established Surfer workflows with QGIS rather than replacing Surfer or claiming novel GRD support. Both import and export matter. The intended fields are geology, geophysics, hydrogeology, environmental studies and mineral exploration. Dedicated Processing tools consolidate existing GDAL capabilities and practical conversion settings. Explain the four workflows, supported read/write formats, CRS assignment rather than reprojection, NoData semantics and batch output protection. Avoid unsupported claims of lossless round trips, universal format support or measured productivity gains. Keep Japanese and English public descriptions semantically aligned. Review the actual portal rendering and official submission requirements before changing a release package.

## 8. 公開前の吟味
Museは本書とREADMEを照合し、ポータル説明案の日英双方について目的・対象・双方向性・既存機能との関係・制約を確認する。差分と判断理由を統括へ報告する。説明文の変更はコード変更と区別し、最終ZIPの公式提出適合とハッシュ整合を確認する。本書の追加自体は公開済みタグやZIPの変更を要求しない。
