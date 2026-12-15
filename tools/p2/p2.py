"""Hỗ trợ P2 tại máy. Không tự gán nguyên nhân hay ghi nhận phản biện."""
import argparse
import csv
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
LOCAL = ROOT / "local" / "P2"
sys.path.insert(0, str(ROOT))
from check_setup import read_js_data

CAUSES = ("MDL", "LBL", "SNS", "PRC")


def table(path, rows):
    with path.open("x", encoding="utf-8-sig", newline="") as f:
        csv.writer(f).writerows(rows)


def prepare(folder, ids):
    folder.mkdir(parents=True, exist_ok=True)
    roster = [["STT", "ID episode", "Phụ trách", "Kiểm chéo theo kế hoạch"]]
    notes = [["STT", "ID episode", "Việc của P2", "Số đo và đơn vị", "Trước / trong / sau",
              "Giả thuyết", "Phép kiểm phân biệt", "Nhận xét / phản hồi", "Trạng thái"]]
    for i, ep in enumerate(ids):
        role = i // 10
        reviewer = f"P{(role - 1) % 4 + 1}" if i % 10 < 5 else ""
        roster.append([i + 1, ep, f"P{role + 1}", reviewer])
        if 10 <= i < 25:
            notes.append([i + 1, ep, "Phân loại" if i < 20 else "Phản biện P3",
                          "", "", "", "", "", "Chưa làm"])
    for name, rows in [("phan_cong.csv", roster), ("phieu_P2.csv", notes)]:
        if not (folder / name).exists():
            table(folder / name, rows)


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def validate(rows, ids, name):
    if not isinstance(rows, list):
        raise ValueError(f"{name} cần là danh sách JSON.")
    found = {}
    for i, row in enumerate(rows, 1):
        pos = f"{name} dòng {i}"
        if not isinstance(row, dict) or row.get("ep") not in ids:
            raise ValueError(f"{pos} ngoài phần được giao.")
        ep = row["ep"]
        if ep in found:
            raise ValueError(f"{pos} trùng ID. Đối chiếu bản gốc trước khi gộp.")
        if row.get("root_cause") not in CAUSES:
            raise ValueError(f"{pos} sai mã nguyên nhân.")
        ev = row.get("evidence")
        if not isinstance(ev, str) or not re.search(r"[0-9]", ev):
            raise ValueError(f"{pos} thiếu bằng chứng có số.")
        found[ep] = {k: row[k] for k in ("ep", "root_cause", "evidence")}
    if len(found) != len(ids):
        raise ValueError(f"{name} chỉ có {len(found)}/{len(ids)} mục.")
    return [found[ep] for ep in ids]


def verify_sample(code, target):
    # Đối chiếu lệnh gốc với chính hàm lấy mẫu của giao diện, không chạy JS trong gói.
    import tempfile
    LOCAL.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=LOCAL) as tmp:
        out = Path(tmp) / "sample40.json"
        subprocess.run([sys.executable, "-B", "-m", "evalkit", "--sample", code,
                        "--pack", "student_pack", "--out", str(out)], cwd=ROOT,
                       check=True, stdout=subprocess.DEVNULL)
        sample = read(out)
    data = read_js_data(ROOT / "student_pack/triage_data.js", "window.D28 = ")
    all_eps = [e for s in sorted(data["seqs"]) for e in data["seqs"][s]["episodes"]]
    html = (ROOT / "error_triage.html").read_text(encoding="utf-8")
    js = html[html.index("function fnv1a("):html.index('let CODE =')]
    js += 'const {D, ALL, code} = JSON.parse(require("fs").readFileSync(0,"utf8"));'
    js += 'process.stdout.write(JSON.stringify(sampleEps(code).map(e => e.ep)));'
    payload = {"D": {"sample": data.get("sample")}, "code": code,
               "ALL": [{k: e[k] for k in ("ep", "type", "n_frames")} for e in all_eps]}
    ui = json.loads(subprocess.check_output(["node", "-e", js], input=json.dumps(payload).encode()))
    if (sample["group_code"] != code or sample["version"] != (data.get("version") or "v2")
            or sample["version"] != "v2" or sample["iou"] != data["iou"] or sample["iou"] != 0.3
            or sample["n_episodes_total"] != len(all_eps) or sample["sample"] != ui
            or len(ui) != 40 or len(set(ui)) != 40):
        raise ValueError("Mẫu v2 không khớp giao diện hoặc không đủ 40 ID duy nhất.")
    if target.exists():
        if read(target) != sample:
            raise ValueError("Mẫu có sẵn khác kết quả. Đã giữ nguyên bản cũ.")
    else:
        with target.open("x", encoding="utf-8") as f:
            json.dump(sample, f, ensure_ascii=False, indent=2)
            f.write("\n")
    return ui


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("code")
    parser.add_argument("--parts", type=Path, nargs=4, metavar=("P1", "P2", "P3", "P4"))
    parser.add_argument("--check", type=Path, help="Bản nhóm xuất từ giao diện")
    args = parser.parse_args()
    code = args.code.strip().upper()
    if not re.fullmatch("[A-Z0-9_-]{2,24}", code):
        parser.error("Mã nhóm cần 2–24 ký tự A–Z, số, dấu - hoặc _.")
    target = ROOT / "ket-qua/sample40.json"
    if target.exists() and read(target).get("group_code") != code:
        raise ValueError("Đã có mẫu của mã khác. Giữ nguyên tệp.")
    ids = verify_sample(code, target)
    folder = LOCAL / ("nhom_" + code)
    prepare(folder, ids)
    print("Khớp 40/40 ID và thứ tự. Bảng phân công và phiếu P2 tại", folder)
    merged = []
    if args.parts:
        for i, path in enumerate(args.parts):
            merged.extend(validate(read(path), ids[i*10:i*10+10], f"P{i+1}"))
        draft = folder / "triage_nhap.json"
        if draft.exists() and read(draft) != merged:
            raise ValueError("Đã có bản nháp khác. Đổi tên bản cũ để lưu dự phòng.")
        if not draft.exists():
            with draft.open("x", encoding="utf-8") as f:
                json.dump(merged, f, ensure_ascii=False, indent=2)
        print("Đã kiểm bốn phần. Bản nháp để nhập vào thẻ 3 tại", draft)
    if args.check:
        final = validate(read(args.check), ids, "Bản nhóm")
        if merged and merged != final:
            raise ValueError("Bản nhóm khác nội dung bốn bản xuất. Cần đối chiếu.")
        merged = final
    if merged:
        counts = Counter(row["root_cause"] for row in merged)
        print("Đủ 40/40 bằng chứng có số.", " · ".join(f"{k} {counts[k]}" for k in CAUSES))
        print("Cần kiểm nội dung lập luận và phản biện trước khi chốt.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        sys.exit(str(exc))
