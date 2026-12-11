# -*- coding: utf-8 -*-
"""读取 CHITUBOX 导出的 Anycubic 切片文件（.pp1m / .pwsz 等 zip 格式）中的参数。

.pp1m 实际是 zip：anycubic_photon_resins.pwsp（树脂/机器参数 JSON）、
layers_controller.conf（逐层曝光/抬升）、print_info.json、software_info.conf。
"""
import json
import zipfile


def _j(z, name):
    try:
        return json.loads(z.read(name).decode("utf-8"))
    except KeyError:
        return None


def parse_pp1m(path):
    with zipfile.ZipFile(path) as z:
        res = _j(z, "anycubic_photon_resins.pwsp") or {}
        info = _j(z, "print_info.json") or {}
        sw = _j(z, "software_info.conf") or {}
        layers = _j(z, "layers_controller.conf") or {}
    me = res.get("machine_extern", {})
    active = (me.get("active_resins") or [None])[0]
    users = me.get("user_resins", []) + me.get("factory_resins", [])
    user = next((r for r in users if r["property"]["name"] == active), users[0] if users else None)
    factory = (me.get("factory_resins") or [None])[0]
    return {
        "software": sw,
        "print_info": info,
        "machine_type": res.get("machine_type", {}),
        "active_resin": active,
        "user_resin": user,
        "factory_resin": factory,
        "layer_count": layers.get("count"),
        "layers_first": (layers.get("paras") or [])[:20],
    }


def summarize(path):
    """给打印记录用的扁平摘要。"""
    p = parse_pp1m(path)
    r = p["user_resin"] or {}
    sp = r.get("slicepara", {})
    ex = r.get("slice_extpara", {})
    ms = ex.get("multi_state_paras", {})
    mm = lambda v: round(float(v) * 60, 1)  # noqa: E731
    lift = ""
    if ms:
        n0, n1 = ms.get("normal_0", {}), ms.get("normal_1", {})
        lift = (f"普通层 {n0.get('height')}mm@{mm(n0.get('up_speed', 0))} + {n1.get('height')}mm@{mm(n1.get('up_speed', 0))} mm/min")
    return {
        "machine": p["machine_type"].get("name", ""),
        "resin_preset": p["active_resin"] or "",
        "layer_height": round(sp.get("zthick", 0), 3),
        "exposure": round(sp.get("exposure_time", 0), 2),
        "bottom_exposure": round(sp.get("bott_time", 0), 2),
        "bottom_layers": sp.get("bott_layers"),
        "transition_layers": ex.get("transition_layercount"),
        "anti_alias": sp.get("anti_count"),
        "lift": lift,
        "layer_count": p["layer_count"],
        "print_time_min": round(p["print_info"].get("print_time", 0) / 60),
        "volume_ml": round(p["print_info"].get("volume", 0), 1),
        "slicer": f"{p['software'].get('mark', '')} {p['software'].get('version', '')}".strip(),
    }


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(summarize(sys.argv[1]), ensure_ascii=False, indent=1))
