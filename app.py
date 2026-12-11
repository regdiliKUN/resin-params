# -*- coding: utf-8 -*-
"""树脂/切片参数库。

  python app.py                       启动网页（http://127.0.0.1:8765），可查询、记录打印结果
  python app.py query "P1 Max" "ABS"  命令行查推荐参数（含历史记录参考）
  python app.py log --pp1m 文件 --result 成功 [--reason 掉板 --photo 路径 --note ...]
  python app.py history               列出打印记录
只用 Python 标准库（重建数据 build_data.py 需要 openpyxl）。
"""
import argparse
import datetime as dt
import json
import mimetypes
import os
import re
import sys
import threading
import urllib.parse
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
RES = HERE                      # 界面资源（index.html、assets/）；打包后由 desktop.py 改成解包目录
DATA = os.path.join(HERE, "data")  # 数据目录；打包后由 desktop.py 改成 exe 旁边的 data/
PRINTS = os.path.join(DATA, "prints.json")
_lock = threading.Lock()

# 失败原因 → 对应排障条目（troubleshooting 里 symptom 的关键字）
REASONS = {
    "掉板": "掉板", "粘离型膜": "掉板", "细节发胖/孔变小": "发胖", "细柱断/支撑断": "细柱断",
    "层纹开裂": "细柱断", "支撑脱落": "支撑脱落", "底筏翘边": "翘边", "桩孔太紧": "桩孔太紧",
    "桩孔太松": None, "内部积液/空腔开裂": "积液", "曝光不足/缺件": "细柱断", "其他": None,
}


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)


def load_prints():
    if not os.path.exists(PRINTS):
        return []
    with open(PRINTS, encoding="utf-8") as f:
        return json.load(f)


def save_prints(rows):
    tmp = PRINTS + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False, indent=1)
    os.replace(tmp, PRINTS)


def norm(s):
    return re.sub(r"[\s_\-·.()（）]+", "", str(s or "")).lower()


def matches(q, text):
    """q 里每个空格分隔的词都出现在 text 里（忽略大小写/空格/符号）。"""
    t = norm(text)
    return all(norm(w) in t for w in str(q or "").split() if w)


def same_profile(rec, prof):
    """打印记录是否属于这个参数档：有 profile_id 就按 id；否则按机器+树脂+层厚(+颜色)。"""
    if rec.get("profile_id"):
        return rec["profile_id"] == prof["id"]
    m, pm = norm(rec.get("machine")), norm(prof["machine"])
    if not m or not (m in pm or pm in m):
        return False
    if norm(prof["resin"]) not in norm(rec.get("resin", "")) + norm(rec.get("resin_preset", "")):
        return False
    lh = rec.get("layer_height")
    if lh not in (None, "") and abs(float(lh) - prof["layer_height"]) > 1e-6:
        return False
    col = rec.get("color", "")
    if not col:  # 没填颜色 → 算到该层厚的默认（浅色）档
        return prof.get("color_default", False)
    return any(col in c or c in col for c in prof.get("colors", []))


def recommend(machine="", resin="", layer=None, color=""):
    pdata = load("profiles.json")
    prints = load_prints()
    tbl = pdata["troubleshooting"]
    out = []
    for p in pdata["profiles"]:
        if not (matches(machine, p["machine"]) and matches(resin, p["resin"])):
            continue
        if layer and abs(float(layer) - p["layer_height"]) > 1e-6:
            continue
        if color and not any(color in c or c in color for c in p.get("colors", [])):
            continue
        recs = [r for r in prints if same_profile(r, p)]
        ok = [r for r in recs if r.get("result") == "成功"]
        bad = [r for r in recs if r.get("result") != "成功"]
        # 提示做成结构化数据，由界面按所选语言拼句子（命令行用 hint_text 拼中文）
        hints = []
        if ok:
            last = max(ok, key=lambda r: r.get("date", ""))
            hints.append({"t": "last_ok", "date": last.get("date"), "model": last.get("model", ""),
                          "exp": last.get("exposure"), "bot": last.get("bottom_exposure"), "lh": last.get("layer_height")})
            cur = next(i for s in p["sections"] for i in s["items"] if i["key"] == "exposure")["value"]
            if last.get("exposure") not in (None, "") and abs(float(last["exposure"]) - float(cur)) > 1e-6:
                hints.append({"t": "exp_diff", "cur": cur, "last": last["exposure"]})
        tally = {}
        for r in bad:
            for rs in r.get("reasons", []):
                tally[rs] = tally.get(rs, 0) + 1
        for rs, n in sorted(tally.items(), key=lambda x: -x[1]):
            key = REASONS.get(rs)
            fix = next((t["fix"] for t in tbl if key and key in t["symptom"]), None)
            hints.append({"t": "fail", "reason": rs, "n": n, "fix": fix})
        if not recs:
            hints.append({"t": "none"})
        out.append({"profile": p, "history": {"total": len(recs), "success": len(ok), "fail": len(bad),
                                              "records": sorted(recs, key=lambda r: r.get("date", ""), reverse=True)},
                    "hints": hints})
    ref = {}
    if resin:
        # 若已匹配到本地参数档，按它的树脂名在 ELEGOO 表里找（表里写作 "ABS-Like Resin 3.0 +"）
        names = {x["profile"]["resin"] for x in out} or {resin}
        rq = "ABS-Like 3.0 +" if any("3.0+" in n.replace(" ", "") for n in names) else resin
        for r in load("elegoo_reference.json"):
            if not matches(rq, r["resin"]) or (color and not matches(color, r["color"])):
                continue
            k = (r["machine"], r["resin"], r["bottom_exposure_s"], r["exposure_s"], r["layer_mm"],
                 r["lift_mm"], r["lift_speed_mm_min"], r["retract_speed_mm_min"])
            ref.setdefault(k, {**r, "colors": []})["colors"].append(r["color"])
    ref = list(ref.values())
    return {"results": out, "elegoo_reference": ref, "troubleshooting": tbl, "sources": pdata["sources"]}


def hint_text(h):
    """结构化提示 → 中文句子（命令行用）。"""
    if h["t"] == "last_ok":
        return (f"最近一次成功（{h['date']}，{h['model']}）：曝光 {h['exp']} s，"
                f"底层 {h['bot']} s，层厚 {h['lh']} mm")
    if h["t"] == "exp_diff":
        return f"注意：推荐档曝光是 {h['cur']} s，而你最近成功用的是 {h['last']} s，优先参考成功值"
    if h["t"] == "fail":
        return f"历史失败「{h['reason']}」×{h['n']}" + (f" → 建议：{h['fix']}" if h["fix"] else "")
    return "尚无打印记录：这套参数还没有打印验证，先打曝光测试卡"


def add_print(rec):
    rec = {k: v for k, v in rec.items() if v not in (None, "", [])}
    rec.setdefault("date", dt.date.today().isoformat())
    rec["result"] = rec.get("result", "成功")
    with _lock:
        rows = load_prints()
        rec["id"] = max([r.get("id", 0) for r in rows] + [0]) + 1
        rows.append(rec)
        save_prints(rows)
    return rec


def delete_print(pid):
    with _lock:
        rows = load_prints()
        n = len(rows)
        rows = [r for r in rows if r.get("id") != pid]
        save_prints(rows)
    return n != len(rows)


# ---------------- 网页 ----------------
class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _send(self, code, body, ctype="application/json; charset=utf-8"):
        if not isinstance(body, bytes):
            body = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _body(self):
        n = int(self.headers.get("Content-Length") or 0)
        return json.loads(self.rfile.read(n).decode("utf-8") or "{}")

    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        q = {k: v[0] for k, v in urllib.parse.parse_qs(u.query).items()}
        if u.path in ("/", "/index.html"):
            with open(os.path.join(RES, "index.html"), "rb") as f:
                return self._send(200, f.read(), "text/html; charset=utf-8")
        if u.path.startswith("/assets/"):
            p = os.path.join(RES, "assets", os.path.basename(u.path))
            if os.path.isfile(p):
                with open(p, "rb") as f:
                    return self._send(200, f.read(), mimetypes.guess_type(p)[0] or "application/octet-stream")
            return self._send(404, {"error": "not found"})
        if u.path == "/api/recommend":
            return self._send(200, recommend(q.get("machine", ""), q.get("resin", ""), q.get("layer") or None,
                                             q.get("color", "")))
        if u.path == "/api/meta":
            p = load("profiles.json")
            return self._send(200, {"machines": sorted({x["machine"] for x in p["profiles"]}),
                                    "resins": sorted({x["resin"] for x in p["profiles"]}),
                                    "profiles": [{"id": x["id"], "label": f"{x['machine']} · {x['resin']} · {x['variant']}",
                                                  "machine": x["machine"], "resin": x["resin"], "variant": x["variant"]}
                                                 for x in p["profiles"]],
                                    "reasons": list(REASONS), "unreadable": p.get("unreadable", []),
                                    "prints": len(load_prints()), "data_dir": DATA})
        if u.path == "/api/supports":
            return self._send(200, load("supports.json"))
        if u.path == "/api/prints":
            return self._send(200, load_prints())
        if u.path == "/api/elegoo":
            rows = [r for r in load("elegoo_reference.json")
                    if matches(q.get("machine", ""), r["machine"]) and matches(q.get("resin", ""), r["resin"])]
            return self._send(200, rows[:500])
        if u.path == "/photo":
            p = q.get("p", "")
            if os.path.isfile(p) and os.path.splitext(p)[1].lower() in (".jpg", ".jpeg", ".png", ".webp", ".gif", ".bmp"):
                with open(p, "rb") as f:
                    return self._send(200, f.read(), mimetypes.guess_type(p)[0] or "image/jpeg")
            return self._send(404, {"error": "找不到图片或不是图片文件"})
        self._send(404, {"error": "not found"})

    def do_POST(self):
        try:
            b = self._body()
            if self.path == "/api/prints":
                return self._send(200, add_print(b))
            if self.path == "/api/parse_pp1m":
                from pp1m import summarize
                return self._send(200, summarize(b["path"].strip().strip('"')))
            if self.path == "/api/prints/delete":
                return self._send(200, {"deleted": delete_print(int(b["id"]))})
        except Exception as e:  # noqa: BLE001
            return self._send(400, {"error": f"{type(e).__name__}: {e}"})
        self._send(404, {"error": "not found"})


def serve(port, open_browser=True):
    srv = ThreadingHTTPServer(("127.0.0.1", port), H)
    url = f"http://127.0.0.1:{port}/"
    print(f"参数库已启动：{url}  （Ctrl+C 退出）")
    if open_browser:
        threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


# ---------------- 命令行 ----------------
def print_recommend(res):
    if not res["results"]:
        print("没有匹配的参数档。")
    for r in res["results"]:
        p = r["profile"]
        h = r["history"]
        print("=" * 70)
        print(f"{p['machine']} + {p['resin']}  [{p['variant']}]")
        print(f"打印记录：{h['total']} 次（成功 {h['success']} / 失败 {h['fail']}）  {p['summary']}")
        for s in p["sections"]:
            print(f"\n【{s['name']}】")
            for i in s["items"]:
                line = f"  {i['label']}: {i['value']} {i['unit']}  [{i['status']}]"
                for a in i.get("alternatives", []):
                    line += f"\n      另：{a['value']} [{a['status']}] {a.get('note', '')}"
                if i.get("note"):
                    line += f"\n      说明：{i['note']}"
                print(line)
        print("\n【参考】")
        for x in r["hints"]:
            print("  - " + hint_text(x))
    if res["elegoo_reference"]:
        print("\n【ELEGOO 官方表同树脂（其他机型，仅参考）】")
        for e in res["elegoo_reference"][:30]:
            print(f"  {e['machine']:<45} {'/'.join(e['colors'])[:30]:<30} 底层 {e['bottom_exposure_s']:<6} 曝光 {e['exposure_s']:<8} "
                  f"抬升 {e['lift_mm']} @ {e['lift_speed_mm_min']}")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="树脂/切片参数库")
    sub = ap.add_subparsers(dest="cmd")
    s = sub.add_parser("serve")
    s.add_argument("--port", type=int, default=8765)
    s.add_argument("--no-browser", action="store_true")
    q = sub.add_parser("query")
    q.add_argument("machine", nargs="?", default="")
    q.add_argument("resin", nargs="?", default="")
    q.add_argument("--layer")
    q.add_argument("--color", default="")
    lg = sub.add_parser("log")
    lg.add_argument("--pp1m", help="切片文件，自动读出参数")
    lg.add_argument("--profile", help="参数档 id")
    lg.add_argument("--machine")
    lg.add_argument("--resin")
    lg.add_argument("--layer", type=float)
    lg.add_argument("--exposure", type=float)
    lg.add_argument("--bottom", type=float)
    lg.add_argument("--model", default="")
    lg.add_argument("--color", default="")
    lg.add_argument("--result", choices=["成功", "部分失败", "失败"], required=True)
    lg.add_argument("--reason", action="append", default=[], help="可多次：" + "、".join(REASONS))
    lg.add_argument("--photo", action="append", default=[])
    lg.add_argument("--note", default="")
    lg.add_argument("--date")
    sub.add_parser("history")
    a = ap.parse_args()

    if a.cmd in (None, "serve"):
        serve(getattr(a, "port", 8765), not getattr(a, "no_browser", False))
    elif a.cmd == "query":
        print_recommend(recommend(a.machine, a.resin, a.layer, a.color))
    elif a.cmd == "log":
        rec = {}
        if a.pp1m:
            from pp1m import summarize
            rec.update(summarize(a.pp1m))
            rec["slice_file"] = os.path.abspath(a.pp1m)
            rec["model"] = os.path.basename(a.pp1m).split(".stl")[0].split(".pp1m")[0]
            rec.setdefault("resin", "ELEGOO ABS-Like 3.0+" if "ABS" in rec.get("resin_preset", "") else rec.get("resin_preset"))
        for k, v in {"profile_id": a.profile, "machine": a.machine, "resin": a.resin, "layer_height": a.layer,
                     "exposure": a.exposure, "bottom_exposure": a.bottom, "model": a.model, "color": a.color,
                     "result": a.result, "reasons": a.reason, "photos": a.photo, "note": a.note, "date": a.date}.items():
            if v not in (None, "", []):
                rec[k] = v
        print(json.dumps(add_print(rec), ensure_ascii=False, indent=1))
    elif a.cmd == "history":
        for r in load_prints():
            print(f"#{r['id']} {r.get('date')} {r.get('result')} {r.get('model', '')} | {r.get('machine', '')} "
                  f"{r.get('resin', '')} {r.get('layer_height', '')}mm 曝光{r.get('exposure', '')}s "
                  f"| {'、'.join(r.get('reasons', []))} {r.get('note', '')}")


if __name__ == "__main__":
    main()
