"""Core tests (no QGIS needed). Run from the repo root:

    python3 -m pytest tests/test_core.py -q
or: python3 tests/test_core.py
"""

import os
import sys

import numpy as np
from osgeo import gdal

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from surfer_grd_converter.core import (BLANK, batch_grd_to_geotiff,
                                       detect_format, grd_to_geotiff,
                                       grd_to_xyz, raster_to_grd)

DATA = os.path.join(os.path.dirname(__file__), "data")


def setup_module():
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
    import make_dummy_grd
    make_dummy_grd.main(DATA)


def test_detect():
    assert detect_format(os.path.join(DATA, "dummy_gsag.grd")) == "GSAG"
    assert detect_format(os.path.join(DATA, "dummy_gsbg.grd")) == "GSBG"


def test_roundtrip_values(tmp_path):
    out = str(tmp_path / "back.tif")
    grd_to_geotiff(os.path.join(DATA, "dummy_gsag.grd"), out,
                   crs="EPSG:6677")
    ds = gdal.Open(out)
    arr = ds.ReadAsArray()
    assert arr.shape == (5, 5)
    assert arr[0, 0] == 0.0
    assert arr[4, 4] == 24.0
    assert ds.GetProjection()
    ds = None


def test_nodata_value_remap(tmp_path):
    out = str(tmp_path / "remap.tif")
    grd_to_geotiff(os.path.join(DATA, "dummy_gsag.grd"), out,
                   crs="EPSG:6677", nodata_mode="value", nodata_value=-9999.0)
    ds = gdal.Open(out)
    arr = ds.ReadAsArray()
    assert ds.GetRasterBand(1).GetNoDataValue() == -9999.0
    assert arr[2, 2] == -9999.0
    assert not (arr >= BLANK * 0.99).any()
    ds = None


def test_xyz_excludes_blank(tmp_path):
    out = str(tmp_path / "points.csv")
    rows = grd_to_xyz(os.path.join(DATA, "dummy_gsag.grd"), out)
    assert rows == 24  # 25 cells minus 1 blank
    with open(out) as fh:
        assert len(fh.readlines()) == 25  # header + 24 rows


def test_raster_to_gsbg_and_batch(tmp_path):
    grd = str(tmp_path / "made.grd")
    raster_to_grd(os.path.join(DATA, "dummy.tif"), grd, driver="GSBG")
    assert detect_format(grd) == "GSBG"
    results = batch_grd_to_geotiff(DATA, str(tmp_path / "batch"))
    assert all(r["status"] == "ok" for r in results)
    assert len(results) == 2


def test_gs7bg_write_refused(tmp_path):
    try:
        raster_to_grd(os.path.join(DATA, "dummy.tif"),
                      str(tmp_path / "x.grd"), driver="GS7BG")
    except ValueError:
        return
    raise AssertionError("GS7BG writing must be refused in v0.1")


def test_detect_gs7bg(tmp_path):
    # Regression (2026-11-27): Surfer 7 files start with "DSRB", not
    # "DSRF". The header tag Id 0x42525344 is stored little-endian
    # (Golden Software spec), and GDAL-written GS7BG files confirm it.
    out = str(tmp_path / "made_gs7bg.grd")
    gdal.Translate(out, os.path.join(DATA, "dummy.tif"),
                   options=gdal.TranslateOptions(format="GS7BG"))
    with open(out, "rb") as fh:
        assert fh.read(4) == b"DSRB"
    assert detect_format(out) == "GS7BG"


def _write_gs7bg_custom_blank(path):
    """Hand-built Surfer 7 grid (spec layout) whose header BlankValue
    is 1e30, not the Surfer standard 1.70141e38. 2x2 nodes:
    bottom row (y=200): 1, blank; top row (y=220): 2, 3."""
    import struct
    blank = 1e30
    with open(path, "wb") as fh:
        fh.write(b"DSRB" + struct.pack("<i", 4) + struct.pack("<i", 1))
        grid = struct.pack("<iidddddd", 2, 2, 100.0, 200.0, 10.0, 20.0,
                           1.0, 3.0) + struct.pack("<dd", 0.0, blank)
        fh.write(b"GRID" + struct.pack("<i", len(grid)) + grid)
        data = struct.pack("<dddd", 1.0, blank, 2.0, 3.0)
        fh.write(b"DATA" + struct.pack("<i", len(data)) + data)


def test_gs7bg_custom_blank(tmp_path):
    # Independent-inspection blocker (2026-11-27): with a header blank
    # value other than the Surfer standard, the default GeoTIFF output
    # must still mask the blank cell and XYZ must drop the blank row.
    src = str(tmp_path / "custom_blank.grd")
    _write_gs7bg_custom_blank(src)
    ds = gdal.Open(src)
    assert ds.GetRasterBand(1).GetNoDataValue() == 1e30
    ds = None
    assert detect_format(src) == "GS7BG"
    out = str(tmp_path / "custom_blank.tif")
    grd_to_geotiff(src, out)
    ds = gdal.Open(out)
    assert ds.GetRasterBand(1).GetNoDataValue() == 1e30
    mask = ds.GetRasterBand(1).GetMaskBand().ReadAsArray()
    assert mask.tolist() == [[255, 255], [255, 0]], mask.tolist()
    ds = None
    csv_out = str(tmp_path / "custom_blank.csv")
    rows = grd_to_xyz(src, csv_out)
    assert rows == 3, rows


def test_batch_skips_directory_and_continues(tmp_path):
    # A directory named *.grd must not abort the whole batch.
    src_dir = tmp_path / "in"
    src_dir.mkdir()
    (src_dir / "aaa.grd").mkdir()
    import shutil
    shutil.copy(os.path.join(DATA, "dummy_gsag.grd"),
                str(src_dir / "bbb.grd"))
    results = batch_grd_to_geotiff(str(src_dir), str(tmp_path / "out"))
    by_name = {r["file"]: r for r in results}
    assert by_name["aaa.grd"]["status"] == "failed"
    assert by_name["bbb.grd"]["status"] == "ok"
    assert os.path.exists(str(tmp_path / "out" / "bbb.tif"))


def test_batch_output_name_collision(tmp_path):
    # a.GRD and a.grd both map to a.tif: one must be reported as a
    # collision, not silently overwritten with two "ok" results.
    src_dir = tmp_path / "in_collision"
    src_dir.mkdir()
    import shutil
    shutil.copy(os.path.join(DATA, "dummy_gsag.grd"),
                str(src_dir / "x.GRD"))
    shutil.copy(os.path.join(DATA, "dummy_gsbg.grd"),
                str(src_dir / "x.grd"))
    results = batch_grd_to_geotiff(str(src_dir),
                                   str(tmp_path / "out_collision"))
    statuses = sorted(r["status"] for r in results)
    assert statuses == ["failed", "ok"], results
    failed = [r for r in results if r["status"] == "failed"][0]
    assert "collides" in failed["error"]


def test_batch_preserves_existing_output(tmp_path):
    # A pre-existing GeoTIFF in the output folder must survive a
    # batch rerun byte-for-byte, be reported as skipped (not ok),
    # and not stop later files from converting.
    import hashlib
    import shutil
    src_dir = tmp_path / "in_exist"
    src_dir.mkdir()
    out_dir = tmp_path / "out_exist"
    out_dir.mkdir()
    shutil.copy(os.path.join(DATA, "dummy_gsag.grd"),
                str(src_dir / "sample.grd"))
    shutil.copy(os.path.join(DATA, "dummy_gsag.grd"),
                str(src_dir / "other.grd"))
    sentinel = b"PRE-EXISTING RESULT - DO NOT OVERWRITE"
    existing = out_dir / "sample.tif"
    existing.write_bytes(sentinel)
    before = hashlib.sha256(sentinel).hexdigest()
    results = batch_grd_to_geotiff(str(src_dir), str(out_dir))
    by_file = {r["file"]: r for r in results}
    after = hashlib.sha256(existing.read_bytes()).hexdigest()
    assert before == after, "existing output was overwritten"
    assert by_file["sample.grd"]["status"] == "skipped", by_file
    assert by_file["other.grd"]["status"] == "ok", by_file
    assert (out_dir / "other.tif").exists()


def test_batch_existing_output_case_insensitive(tmp_path):
    # Windows filesystems are case-insensitive: an existing
    # SAMPLE.TIF must also protect sample.grd -> sample.tif.
    import shutil
    src_dir = tmp_path / "in_case"
    src_dir.mkdir()
    out_dir = tmp_path / "out_case"
    out_dir.mkdir()
    shutil.copy(os.path.join(DATA, "dummy_gsag.grd"),
                str(src_dir / "sample.grd"))
    (out_dir / "SAMPLE.TIF").write_bytes(b"upper case sentinel")
    results = batch_grd_to_geotiff(str(src_dir), str(out_dir))
    assert results[0]["status"] == "skipped", results
    assert not (out_dir / "sample.tif").exists()


if __name__ == "__main__":
    import tempfile
    from pathlib import Path
    setup_module()
    tmp = Path(tempfile.mkdtemp())
    test_detect()
    test_roundtrip_values(tmp)
    test_nodata_value_remap(tmp)
    test_xyz_excludes_blank(tmp)
    test_raster_to_gsbg_and_batch(tmp)
    test_gs7bg_write_refused(tmp)
    test_detect_gs7bg(tmp)
    test_gs7bg_custom_blank(tmp)
    test_batch_skips_directory_and_continues(tmp)
    test_batch_output_name_collision(tmp)
    test_batch_preserves_existing_output(tmp)
    test_batch_existing_output_case_insensitive(tmp)
    print("all core tests passed")

