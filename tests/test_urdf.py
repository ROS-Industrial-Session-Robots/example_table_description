"""Integrity tests for the example table URDF/xacro description.

Needs ROS sourced (xacro resolves $(find example_table_description)).
Run from the repo root: python3 -m pytest tests
"""
import os
import shutil
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
PACKAGE = "example_table_description"
EXPECTED_FRAMES = {"table", "table_top_center", "pickup_frame", "place_frame", "inspection_frame"}


@pytest.fixture(scope="session")
def urdf(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """Expand the composer with this checkout registered as the ament package."""
    prefix = tmp_path_factory.mktemp("prefix")
    (prefix / "share").mkdir()
    (prefix / "share" / PACKAGE).symlink_to(REPO)
    index = prefix / "share" / "ament_index" / "resource_index" / "packages"
    index.mkdir(parents=True)
    (index / PACKAGE).touch()
    env = dict(os.environ)
    env["AMENT_PREFIX_PATH"] = os.pathsep.join(filter(None, [str(prefix), env.get("AMENT_PREFIX_PATH")]))
    out = tmp_path_factory.mktemp("urdf") / "table_example.urdf"
    out.write_text(subprocess.run(
        ["xacro", str(REPO / "urdf" / "table_example.urdf.xacro")],
        capture_output=True, text=True, check=True, env=env,
    ).stdout)
    return out


def test_urdf_is_syntactically_valid(urdf: Path) -> None:
    if shutil.which("check_urdf") is None:
        pytest.skip("check_urdf not installed (apt install liburdfdom-tools)")
    result = subprocess.run(["check_urdf", str(urdf)], capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr


def test_expected_frames_exist(urdf: Path) -> None:
    links = {link.get("name") for link in ET.parse(urdf).getroot().findall("link")}
    assert EXPECTED_FRAMES <= links, EXPECTED_FRAMES - links


def test_all_referenced_meshes_exist(urdf: Path) -> None:
    meshes = [m.get("filename") for m in ET.parse(urdf).getroot().iter("mesh")]
    assert meshes
    missing = []
    for filename in meshes:
        if filename.startswith(f"package://{PACKAGE}/"):
            path = REPO / filename[len(f"package://{PACKAGE}/"):]
        elif filename.startswith("file://"):
            # $(find) resolves through the symlinked checkout registered in the fixture.
            path = Path(filename[len("file://"):])
        else:
            path = Path(filename)
        if not path.is_file():
            missing.append(filename)
    assert not missing


def test_meshes_are_valid_collada() -> None:
    meshes = list((REPO / "meshes").glob("*.dae"))
    assert meshes
    for mesh in meshes:
        root = ET.parse(mesh).getroot()
        assert root.tag.endswith("COLLADA"), mesh.name


def test_inertias_are_physically_plausible(urdf: Path) -> None:
    for link in ET.parse(urdf).getroot().findall("link"):
        inertial = link.find("inertial")
        if inertial is None:
            continue
        assert float(inertial.find("mass").get("value")) > 0, link.get("name")
        i = inertial.find("inertia")
        ixx, iyy, izz = (float(i.get(k)) for k in ("ixx", "iyy", "izz"))
        assert min(ixx, iyy, izz) > 0, link.get("name")
        assert ixx + iyy >= izz and ixx + izz >= iyy and iyy + izz >= ixx, link.get("name")
