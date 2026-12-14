"""Bonus Day 27: oriented BEV overlap candidates + a numerical review queue.

Python 3.10+, standard library only. Reads practice sequences 01-04 and flags;
writes a standalone HTML and aggregate CSVs beside this script by default.
"""
import argparse
import csv
import itertools
import json
import math
from collections import defaultdict
from pathlib import Path

EPS = 1e-10
SEQUENCES = tuple(f"sequence_{number:02d}" for number in range(1, 5))


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def subtract(a, b):
    return a[0] - b[0], a[1] - b[1]


def footprint(box):
    """Counterclockwise rectangle, yaw in radians, x/y/l/w in metres."""
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    result = []
    for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        dx, dy = x * box["l"] / 2, y * box["w"] / 2
        result.append((box["x"] + c * dx - s * dy,
                       box["y"] + s * dx + c * dy))
    return result


def polygon_area(points):
    if len(points) < 3:
        return 0.0
    # Translate to the first vertex to reduce cancellation for large coordinates.
    base = points[0]
    return abs(sum(cross(subtract(a, base), subtract(b, base))
                   for a, b in zip(points, points[1:] + points[:1]))) / 2


def intersection_polygon(subject, clip):
    """Sutherland-Hodgman clipping against a convex counterclockwise polygon."""
    output = list(subject)
    for a, b in zip(clip, clip[1:] + clip[:1]):
        if not output:
            break
        edge = subtract(b, a)
        previous, output_old = output[-1], output
        output = []
        ds = cross(edge, subtract(previous, a))
        for current in output_old:
            de = cross(edge, subtract(current, a))
            prev_in, cur_in = ds >= -EPS, de >= -EPS
            if prev_in != cur_in:
                denominator = ds - de
                if abs(denominator) > EPS:
                    t = max(0.0, min(1.0, ds / denominator))
                    output.append((previous[0] + t * (current[0] - previous[0]),
                                   previous[1] + t * (current[1] - previous[1])))
            if cur_in:
                output.append(current)
            previous, ds = current, de
    return output


def overlap_ratio(a, b):
    """Intersection / smaller footprint area, not IoU. Touching yields zero."""
    radius = math.hypot(a["l"], a["w"]) / 2 + math.hypot(b["l"], b["w"]) / 2
    if math.hypot(a["x"] - b["x"], a["y"] - b["y"]) >= radius:
        return 0.0
    area = polygon_area(intersection_polygon(footprint(a), footprint(b)))
    return min(1.0, max(0.0, area / min(a["l"] * a["w"], b["l"] * b["w"])))


def consecutive_runs(frames):
    runs = []
    for frame in sorted(frames):
        if not runs or frame != runs[-1][-1] + 1:
            runs.append([])
        runs[-1].append(frame)
    return runs


def read_labels(path):
    frames = json.loads(path.read_text(encoding="utf-8-sig"))["frames"]
    seen = set()
    for row in frames:
        frame = row["frame"]
        if not isinstance(frame, int) or isinstance(frame, bool) or frame < 0 or frame in seen:
            raise ValueError(f"{path}: invalid or repeated frame {frame}")
        seen.add(frame)
        tracks = set()
        for box in row["objects"]:
            tid = box["track_id"]
            if not isinstance(tid, int) or isinstance(tid, bool) or tid in tracks:
                raise ValueError(f"{path}: invalid or repeated track {tid} at {frame}")
            tracks.add(tid)
            for key in ("x", "y", "l", "w", "yaw"):
                value = box[key]
                if not isinstance(value, (int, float)) or not math.isfinite(value):
                    raise ValueError(f"{path}: nonfinite {key} at {frame}/{tid}")
            if box["l"] <= 0 or box["w"] <= 0:
                raise ValueError(f"{path}: nonpositive footprint at {frame}/{tid}")
    return sorted(frames, key=lambda row: row["frame"])


def analyze_sequence(seq_dir, flags_path, minimum, minimum_frames):
    rows = read_labels(seq_dir / "labels.json")
    positive, qualifying = defaultdict(dict), defaultdict(dict)
    comparisons = 0
    for row in rows:
        objects = sorted((b for b in row["objects"] if b.get("cls") == "Car"),
                         key=lambda b: b["track_id"])
        for a, b in itertools.combinations(objects, 2):
            comparisons += 1
            pair = (a["track_id"], b["track_id"])
            ratio = overlap_ratio(a, b)
            if ratio > EPS:
                positive[pair][row["frame"]] = ratio
            if ratio >= minimum:
                qualifying[pair][row["frame"]] = ratio
    with flags_path.open(encoding="utf-8-sig", newline="") as stream:
        old = list(csv.DictReader(stream))
    queue = []
    for pair, values in qualifying.items():
        for run in consecutive_runs(values):
            if len(run) < minimum_frames:
                continue
            peak_frame = max(run, key=lambda f: values[f])
            queue.append({
                "sequence": seq_dir.name, "tracks": list(pair),
                "frame_from": run[0], "frame_to": run[-1], "frames": len(run),
                "peak_frame": peak_frame, "peak_ratio": round(values[peak_frame], 6),
                "min_ratio": round(min(values[f] for f in run), 6),
                "series": [{"frame": f, "ratio": round(values[f], 6)} for f in run],
                "status": "candidate_not_visually_confirmed",
            })
    return {
        "sequence": seq_dir.name, "frames": len(rows), "pair_frame_comparisons": comparisons,
        "old_flags": len(old),
        "old_overlap_flags": sum(row["rule"] == "bev_overlap" for row in old),
        "positive_overlap_pair_frames": sum(map(len, positive.values())),
        "qualified_pair_frames": sum(map(len, qualifying.values())),
        "persistent_pair_frames": sum(item["frames"] for item in queue),
        "candidate_segments": len(queue),
        "positive_pairs": [{"tracks": list(pair), "frames": len(values),
                            "frame_from": min(values), "frame_to": max(values),
                            "min_ratio": round(min(values.values()), 6),
                            "max_ratio": round(max(values.values()), 6)}
                           for pair, values in sorted(positive.items())],
        "queue": queue,
    }


def geometry_self_check():
    """Known analytic areas, independent of labels or CVAT observations."""
    square = dict(x=0.0, y=0.0, l=2.0, w=2.0, yaw=0.0)
    cases = [
        (square, square, 1.0),
        (square, dict(square, x=5.0), 0.0),
        (square, dict(square, x=2.0), 0.0),
        (square, dict(square, x=1.0), 0.5),
        (square, dict(square, l=1.0, w=1.0), 1.0),
        (square, dict(square, yaw=math.pi / 4), 2 * (math.sqrt(2) - 1)),
    ]
    for a, b, expected in cases:
        for left, right in ((a, b), (b, a)):
            result = overlap_ratio(left, right)
            if not math.isclose(result, expected, abs_tol=1e-8):
                raise AssertionError((result, expected))
    print("Geometry self-check: 12/12 analytic and symmetry comparisons passed.")


PAGE = r'''<!doctype html>
<html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>FusionAudit - Chồng lấn và hàng đợi kiểm tra</title>
<style>
:root{color-scheme:light;--ink:#142e40;--muted:#526c7a;--teal:#087f76;--orange:#af581d;--line:#d5e1e7}
*{box-sizing:border-box}body{margin:0;background:#f3f7f8;color:var(--ink);font:16px/1.6 system-ui,Arial,sans-serif}
main{max-width:1190px;margin:auto;padding:36px 28px}h1{font-size:34px;line-height:1.2;margin:8px 0 14px}h2{font-size:23px;margin:32px 0 12px}p{margin:8px 0}.kicker{color:var(--teal);font-weight:700;font-size:13px;letter-spacing:.08em}
.sub,.muted{color:var(--muted)}.metrics{display:flex;gap:44px;flex-wrap:wrap;border-block:1px solid var(--line);padding:18px 0;margin:25px 0}.metrics strong{display:block;color:var(--teal);font-size:35px;line-height:1.2}.notice{padding:12px 16px;border-left:4px solid var(--orange);background:#fff3e7}
table{width:100%;border-collapse:collapse;background:#fff}th,td{text-align:left;padding:12px;border-bottom:1px solid var(--line)}th{font-size:14px;color:var(--muted)}.num{text-align:right;font-variant-numeric:tabular-nums}.scroll{overflow:auto}select,button{font:inherit;padding:7px 12px;border:1px solid #93acb8;background:white;border-radius:4px;color:var(--ink)}button{cursor:pointer}button:hover,button:focus-visible{background:#e1f4ef;outline:2px solid var(--teal)}.tools{display:flex;gap:16px;align-items:center;flex-wrap:wrap;margin:12px 0}.selected{background:#e7f4f1}
#detail{border:1px solid var(--line);background:white;padding:22px;margin-top:18px}svg{width:100%;height:auto;display:block}.chart-label{font:13px Arial;fill:#526c7a}.small{font-size:14px}.tag{color:var(--orange);font-weight:600}footer{margin-top:36px;border-top:1px solid var(--line);padding-top:16px;font-size:13px;color:var(--muted)}code{background:#e7edf1;padding:2px 5px}a{color:var(--teal)}
</style><main><div class="kicker">NGUYENGIAHUY / DAY 27 / BONUS</div>
<h1>Chồng lấn cuboid và frame nên kiểm trước</h1>
<p class="sub">Ghép kiểm tra vật lý với hàng đợi ưu tiên. Chỉ phân tích số liệu thực hành sequence 01-04.</p>
<div class="metrics" id="metrics"></div>
<p class="notice">Đây là ứng viên hình học cần xác minh. Chồng lấn từ trên xuống chưa chứng minh lỗi nhãn, va chạm thật hoặc sai đồng bộ.</p>
<h2>Trước / sau trên dữ liệu nhóm</h2>
<p class="small muted">Trước: đếm cờ chồng lấn trong flags_01..04.csv. Sau: nhóm cặp-frame thành đoạn liên tục và chọn frame có tỷ lệ chồng lớn nhất. Chưa đo thời gian hay precision CVAT.</p>
<p class="small">Tải số liệu CSV: <a href="overlap_summary.csv" download>Tổng hợp 4 sequence</a> · <a href="overlap_candidates.csv" download>Hàng đợi ứng viên</a> · <a href="overlap_frames.csv" download>Tỷ lệ theo frame</a>. Đơn vị tỷ lệ trong CSV: %.</p>
<div class="scroll"><table><thead><tr><th>Sequence</th><th class="num">Cờ cũ</th><th class="num">Cờ chồng lấn cũ</th><th class="num">Cặp-frame qua ngưỡng*</th><th class="num">Đoạn cần kiểm</th></tr></thead><tbody id="summary"></tbody></table></div>
<p class="small muted" id="params"></p>
<h2>Hàng đợi theo mức chồng lấn cực đại</h2>
<div class="tools"><label for="seq">Sequence</label><select id="seq"><option value="all">Tất cả</option></select><span class="muted small">Chọn một đoạn để xem biểu đồ và frame gợi ý.</span></div>
<div class="scroll"><table><thead><tr><th>Ưu tiên</th><th>Sequence</th><th>Cặp track</th><th>Đoạn frame</th><th class="num">Chồng lấn lớn nhất</th><th>Kiểm số liệu</th></tr></thead><tbody id="queue"></tbody></table></div>
<section id="detail" aria-live="polite"></section>
<h2>Cách dùng trong CVAT</h2><p>Chép sequence, cặp track và frame gợi ý vào task CVAT tương ứng. Đối chiếu nhãn 3D, điểm LiDAR và camera phù hợp trước khi kết luận.</p>
<p>Mở ảnh camera để xác nhận phải ghi lượt thật vào <code>ket-qua/audit_log.csv</code>. Trang này chỉ hiển thị phần trăm và số frame nên không phát sinh lượt ảnh.</p>
<footer>Nguồn: labels.json của sequence 01-04 và flags_01..04.csv trên máy chạy. Không tải mạng, không nhúng ảnh, point cloud hay tọa độ nhãn. Công cụ không sửa dữ liệu hoặc flags_holdout.csv.</footer>
<script id="data" type="application/json">__DATA__</script><script>
const D=JSON.parse(document.getElementById('data').textContent),Q=D.queue;
const pct=x=>(x*100).toFixed(1)+'%',el=id=>document.getElementById(id);
el('metrics').innerHTML=[[D.totals.old_overlap_flags+' → '+Q.length,'cờ chồng lấn cũ / đoạn ứng viên mới'],[D.totals.persistent_pair_frames+' → '+Q.length,'cặp-frame / frame gợi ý'],[D.totals.frames,'frame đầu vào đã phân tích']].map(x=>`<div><strong>${x[0]}</strong><span>${x[1]}</span></div>`).join('');
el('summary').innerHTML=D.sequences.map(s=>`<tr><td>${s.sequence}</td><td class="num">${s.old_flags}</td><td class="num">${s.old_overlap_flags}</td><td class="num">${s.persistent_pair_frames}</td><td class="num">${s.candidate_segments}</td></tr>`).join('');
el('params').textContent=`* Chồng lấn = diện tích giao / diện tích box nhỏ hơn, tối thiểu ${pct(D.parameters.min_overlap)} và ${D.parameters.min_frames} frame liên tiếp. Bảng đếm các frame thuộc đoạn đủ dài. Ngưỡng bonus riêng, không sửa thresholds.yaml.`;
D.sequences.forEach(s=>{const o=document.createElement('option');o.value=s.sequence;o.textContent=s.sequence;el('seq').appendChild(o)});
let chosen=null;
function drawQueue(){const seq=el('seq').value,visible=Q.map((q,i)=>({...q,index:i})).filter(q=>seq==='all'||q.sequence===seq);
el('queue').innerHTML=visible.map(q=>`<tr class="${chosen===q.index?'selected':''}"><td>${q.index+1}</td><td>${q.sequence}</td><td>${q.tracks.join(' / ')}</td><td>${q.frame_from}-${q.frame_to}</td><td class="num">${pct(q.peak_ratio)}</td><td><button data-i="${q.index}">Frame ${q.peak_frame}</button></td></tr>`).join('')||'<tr><td colspan="6">Không có đoạn qua ngưỡng trong sequence này. Chưa thể kết luận sequence sạch.</td></tr>';
document.querySelectorAll('button[data-i]').forEach(b=>b.addEventListener('click',()=>select(+b.dataset.i)));
return visible}
function select(index){chosen=index;drawQueue();const q=Q[index],w=980,h=230,p=42,cw=(w-2*p)/q.series.length;
const bars=q.series.map((r,i)=>{const bh=r.ratio*150,x=p+i*cw;return `<rect x="${x+3}" y="${185-bh}" width="${Math.max(2,cw-6)}" height="${bh}" fill="${r.frame===q.peak_frame?'#087f76':'#729daf'}"><title>Frame ${r.frame}: ${pct(r.ratio)}</title></rect><text x="${x+cw/2}" y="208" text-anchor="middle" class="chart-label">${r.frame}</text>`}).join('');
el('detail').innerHTML=`<div class="tag">CẦN XÁC MINH</div><h3>${q.sequence} · tracks ${q.tracks.join(' / ')} · frame ${q.frame_from}-${q.frame_to}</h3><p><strong>Gợi ý mở frame ${q.peak_frame}</strong>: chồng lấn ${pct(q.peak_ratio)}. Còn ${q.frames-1} frame cùng đoạn cần đối chiếu để xác minh đủ phạm vi.</p><svg role="img" aria-label="Tỷ lệ chồng lấn theo frame" viewBox="0 0 ${w} ${h}"><text x="0" y="40" class="chart-label">100%</text><text x="12" y="185" class="chart-label">0%</text><line x1="${p}" x2="${w-p}" y1="185" y2="185" stroke="#cedde3"/>${bars}<line x1="${p}" x2="${w-p}" y1="${185-D.parameters.min_overlap*150}" y2="${185-D.parameters.min_overlap*150}" stroke="#af581d" stroke-dasharray="5 4"/></svg><p class="small muted">Trục ngang: frame. Trục dọc: diện tích giao / box nhỏ hơn (0-100%). Nét đứt: ngưỡng ${pct(D.parameters.min_overlap)}. Chọn frame cực đại chỉ để bắt đầu kiểm tra, chưa thay thế việc xem đủ đoạn.</p>`}
function filter(){const visible=drawQueue();if(visible.length)select(visible[0].index);else{chosen=null;el('detail').textContent='Không có đoạn ứng viên để hiển thị.'}}
el('seq').addEventListener('change',filter);filter();
</script></main></html>'''


def write_csv(path, columns, rows):
    """UTF-8 BOM keeps spreadsheet viewers on Windows from guessing encoding."""
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def export_csvs(out_dir, report):
    summary_columns = ["sequence", "frames", "pair_frame_comparisons", "old_flags",
                       "old_overlap_flags", "positive_overlap_pair_frames",
                       "qualified_pair_frames", "persistent_pair_frames", "candidate_segments"]
    summary = [{key: seq[key] for key in summary_columns} for seq in report["sequences"]]
    for row in summary:
        row.update(min_overlap_percent=report["parameters"]["min_overlap"] * 100,
                   min_frames=report["parameters"]["min_frames"])
    write_csv(out_dir / "overlap_summary.csv",
              summary_columns + ["min_overlap_percent", "min_frames"], summary)
    candidates, frames = [], []
    for priority, item in enumerate(report["queue"], 1):
        identity = {"priority": priority, "sequence": item["sequence"],
                    "track_a": item["tracks"][0], "track_b": item["tracks"][1]}
        candidates.append({**identity, "frame_from": item["frame_from"],
                           "frame_to": item["frame_to"], "frames": item["frames"],
                           "peak_frame": item["peak_frame"],
                           "peak_overlap_percent": round(item["peak_ratio"] * 100, 4),
                           "min_overlap_percent": round(item["min_ratio"] * 100, 4),
                           "status": item["status"]})
        frames.extend({**identity, "frame": point["frame"],
                       "overlap_percent": round(point["ratio"] * 100, 4)}
                      for point in item["series"])
    write_csv(out_dir / "overlap_candidates.csv",
              ["priority", "sequence", "track_a", "track_b", "frame_from", "frame_to",
               "frames", "peak_frame", "peak_overlap_percent", "min_overlap_percent", "status"],
              candidates)
    write_csv(out_dir / "overlap_frames.csv",
              ["priority", "sequence", "track_a", "track_b", "frame", "overlap_percent"], frames)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path("data"))
    parser.add_argument("--flags-dir", type=Path, default=Path("ket-qua"))
    parser.add_argument("--out-dir", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--min-overlap", type=float, default=0.10)
    parser.add_argument("--min-frames", type=int, default=3)
    parser.add_argument("--self-check", action="store_true")
    args = parser.parse_args()
    if args.self_check:
        geometry_self_check()
        return
    if not 0 < args.min_overlap <= 1 or args.min_frames < 1:
        parser.error("min-overlap must be in (0,1], min-frames >= 1")
    if args.out_dir.resolve().is_relative_to(args.data.resolve()):
        parser.error("out-dir must be outside data/")
    # Explicit list intentionally excludes holdout sequence_05.
    sequences = [analyze_sequence(args.data / name,
                                 args.flags_dir / f"flags_{name[-2:]}.csv",
                                 args.min_overlap, args.min_frames) for name in SEQUENCES]
    queue = [q for result in sequences for q in result["queue"]]
    queue.sort(key=lambda q: (-q["peak_ratio"], -q["frames"], q["sequence"], q["tracks"], q["frame_from"]))
    totals = {key: sum(row[key] for row in sequences) for key in (
        "frames", "pair_frame_comparisons", "old_flags", "old_overlap_flags",
        "positive_overlap_pair_frames", "qualified_pair_frames",
        "persistent_pair_frames", "candidate_segments")}
    report = {"parameters": {"min_overlap": args.min_overlap, "min_frames": args.min_frames,
                             "metric": "intersection / smaller BEV footprint area"},
              "sequences": sequences, "queue": queue, "totals": totals}
    args.out_dir.mkdir(parents=True, exist_ok=True)
    export_csvs(args.out_dir, report)
    encoded = json.dumps(report, ensure_ascii=False).replace("<", "\\u003c")
    (args.out_dir / "overlap_report.html").write_text(PAGE.replace("__DATA__", encoded), encoding="utf-8")
    for result in sequences:
        print(f"{result['sequence']}: old={result['old_flags']}, "
              f"old_overlap={result['old_overlap_flags']}, "
              f"pair_frames={result['persistent_pair_frames']}, "
              f"segments={result['candidate_segments']}")
    print(json.dumps(totals, sort_keys=True))
    print("Report:", args.out_dir / "overlap_report.html")
    print("CSVs:", args.out_dir / "overlap_summary.csv",
          args.out_dir / "overlap_candidates.csv", args.out_dir / "overlap_frames.csv")


if __name__ == "__main__":
    main()
