"""So sánh các hộp khớp v1 và v2 theo thứ tự trong mẫu nhóm."""
import argparse
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from evalkit.core import load_seq, match_all
from evalkit.episodes import build_episodes
from p2 import read


def describe(seq, matches, i):
    j = matches["lab_match"][i]
    if j < 0:
        return "—"
    preds = seq["preds"]
    return (f"P{preds['id'][j]} c{preds['cls'][j]} "
            f"IoU={matches['pair_iou'][i]:.3f} {geometry(preds['box'][j])}")


def geometry(box):
    return (f"{box[3]:.2f}×{box[4]:.2f}×{box[5]:.2f} m "
            f"yaw={np.rad2deg(box[6]) % 360:.1f}°")


def measure(number, ep, versions):
    v2, _ = versions[1]
    labels = v2["labels"]
    print(f"\n#{number} {ep['ep']} · frame {ep['f0']}–{ep['f1']}")
    # For prediction-side switches, compare the same label rows across versions.
    if ep["side"] == "L":
        tracks = [ep["track"]]
    else:
        tracks = list(ep["other_ids"])
        if not tracks:
            print("Dự đoán không có nhãn khớp. Xem trực tiếp ở thẻ 3.")
            return
    for i in np.flatnonzero(np.isin(labels["id"], tracks)):
        f, tid = int(labels["frame"][i]), int(labels["id"][i])
        box = labels["box"][i]
        points = v2["support"].get(("label", f, tid), ("?",))[0]
        print(f"f{f} L{tid} c{labels['cls'][i]} ({box[0]:.2f}, {box[1]:.2f}) "
              f"{points} điểm {geometry(box)}", *(
                  f"{seq['version']} {describe(seq, matches, i)}" for seq, matches in versions
              ), sep=" | ")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("items", type=int, choices=range(1, 41), nargs="*", metavar="STT")
    args = parser.parse_args()
    sample = read(ROOT / "ket-qua/sample40.json")
    ids = sample["sample"]
    if (sample["version"] != "v2" or sample["iou"] != 0.3
            or len(ids) != 40 or len(set(ids)) != 40):
        parser.error("Kiểm lại mẫu v2 có 40 ID duy nhất và IoU 0,3.")
    cache = {}
    for number in args.items or range(11, 26):
        code = ids[number - 1]
        name = "sequence_" + code.split("-")[0]
        if name not in cache:
            versions = []
            for v1 in (True, False):
                seq = load_seq(name, pack=ROOT / "student_pack", v1=v1)
                versions.append((seq, match_all(seq)))
            episodes = {e["ep"]: e for e in build_episodes(*versions[1])}
            cache[name] = versions, episodes
        versions, episodes = cache[name]
        measure(number, episodes[code], versions)


if __name__ == "__main__":
    main()
