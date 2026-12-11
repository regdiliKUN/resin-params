# -*- coding: utf-8 -*-
"""从原始资料生成 data/ 下的结构化参数（只读原始文件，只写本目录）。

用法：python build_data.py
- data/profiles.json        机器+树脂推荐参数档（含每项来源和验证状态）
- data/supports.json        支撑参数档
- data/elegoo_reference.json ELEGOO 官方表（其他机型，供参考）
prints.json（打印记录）不会被覆盖。
"""
import copy
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from pp1m import parse_pp1m  # noqa: E402

DATA = os.path.join(HERE, "data")
# 原始资料放在 sources\ 文件夹（不随仓库发布；data\ 里已是整理好的结果，不重建也能用）
SRC_DIR = os.path.join(HERE, "sources")

SRC_XLSX = os.path.join(SRC_DIR, r"ELEGOO resin settings on Mars Series & Saturn Series & Jupiter Series(official) -20261015.xlsx")
SRC_GUIDE = os.path.join(SRC_DIR, r"ChiTuBox_P1Max_ABSLike3.0+_填写指南.md")
SRC_CFGX = os.path.join(SRC_DIR, r"毛细支撑_20241107.cfgx")
SRC_REPORT = os.path.join(SRC_DIR, r"毛细支撑支撑参数分析报告.docx")
SRC_PP1M = os.path.join(SRC_DIR, r"UMesh_zuomawei6_1.stl_Anycubic Photon P1 Max_ABS-Like_2026_12_03_23_10_00.pp1m")

# 状态（每个参数一项）
S_SLICED = "已用于切片"      # 在你实际导出的切片文件里出现过，但还没有打印结果
S_OFFICIAL = "厂商官方"      # 厂商表/机器固有规格
S_GUIDE = "未验证"           # 只来自指南推算/转述，原始文件已找不到或是换算出来的

SOURCES = {
    "pp1m": {"label": "实际切片文件 UMesh_zuomawei6_1 (.pp1m, CHITUBOX 1.2.3, 2026-12-03)", "path": SRC_PP1M},
    "guide": {"label": "ChiTuBox P1Max ABSLike3.0+ 填写指南", "path": SRC_GUIDE},
    "guide_pwsr": {"label": "指南转述的 abslike3.0+.pwsr（原文件已找不到）", "path": SRC_GUIDE},
    "guide_pwss": {"label": "指南转述的 qq大哥支撑 .pwss（原文件已找不到）", "path": SRC_GUIDE},
    "elegoo": {"label": "ELEGOO 官方树脂参数表 2026-10-15（无 P1 Max，仅同类机型参考）", "path": SRC_XLSX},
    "cfgx": {"label": "毛细支撑_20241107.cfgx（Photon Workshop 支撑预设，原机型 M7 Pro）", "path": SRC_CFGX},
    "report": {"label": "毛细支撑支撑参数分析报告.docx", "path": SRC_REPORT},
    "cones_test": {"label": "2026-12-09 Cones of Calibration 曝光测试（第二次 2.6 s 合格）+ 你的切片设置截图",
                   "path": "theconesofcalibration"},
}

# 0.03 档：2026-12-09 曝光测试打印合格的实测值（切片界面单位 mm/s，这里换成 mm/min 与其它档一致）
_C = {"status": S_SLICED, "source": "cones_test"}
FINE_003_VERIFIED = {
    "zthick": {"value": 0.03, **_C},
    "bott_layers": {"value": 4, **_C, "note": "原来 1 层时满版易整块掉板，改 4 层"},
    "exposure": {"value": 2.6, **_C, "label": "正常曝光（灰；浅色同参考）",
                 "note": "Cones 测试：3.0 s 过曝（FAILURE 后三个长出）→ 2.6 s 合格（SUCCESS 全连、FAILURE 全断）。黑/半透明未测"},
    "bott_time": {"value": 30.0, **_C, "note": "冬天/室温低于 25℃ 可加到 35 s"},
    "transition": {"value": "15 层 / 自动平稳", **_C},
    "off_time": {"value": 2.0, **_C},
    "bott_off_time": {"value": 150.0, **_C},
    "wait": {"value": "0 / 0 / 0 / 0", **_C},
    "bott_seg_near": {"value": "14.0 mm，抬 6.0 / 回 6.0", **_C, "note": "切片里填 14 mm，0.1 / 0.1 mm/s"},
    "bott_seg_far": {"value": "8.0 mm，抬 180.0 / 回 180.0", **_C, "note": "切片里填 8 mm，3.0 / 3.0 mm/s"},
    "norm_seg_near": {"value": "5.0 mm，抬 60.0 / 回 180.0", **_C, "note": "切片里填 5 mm，抬 1.0 / 回 3.0 mm/s"},
    "norm_seg_far": {"value": "8.0 mm，抬 360.0 / 回 360.0", **_C, "note": "切片里填 8 mm，6.0 / 6.0 mm/s"},
    "anti": {"value": "16", **_C, "note": "灰度 0、图像模糊 0"},
    "shrink": {"value": "Auto（X/Y/Z 自动）", **_C, "note": "切片里收缩补偿开 Auto"},
}
FINE_003_SUMMARY = ("2026-12-09 已打印验证：Cones of Calibration 曝光测试 2.6 s 合格（3.0 s 过曝）。"
                    "灰色 ABS-Like 3.0+、NFEP 膜、抗锯齿 16。黑/半透明未测。")
FINE_003_CALIB = [
    "已用 Cones of Calibration 定曝光：灰色 0.03 mm = 2.6 s（3.0 s 过曝）",
    "换颜色（尤其黑/半透明）要重打 Cones；建议转 180° 复测一次排除屏幕一侧偏亮",
    "室温 25–30 ℃；冬天底层曝光加到 35 s",
]


def it(key, label, value, unit="", status=S_SLICED, src="pp1m", note="", alts=None):
    d = {"key": key, "label": label, "value": value, "unit": unit, "status": status, "source": src}
    if note:
        d["note"] = note
    if alts:
        d["alternatives"] = alts
    return d


def alt(value, status, src, note=""):
    d = {"value": value, "status": status, "source": src}
    if note:
        d["note"] = note
    return d


def mmps_to_mmmin(v):
    return round(float(v) * 60, 2)


def build_p1max_abs(pp):
    """P1 Max + ELEGOO ABS-Like 3.0+，0.05 mm 浅色（=你当前在用的那套）。"""
    r = pp["user_resin"]
    sp, ex, ms = r["slicepara"], r["slice_extpara"], r["slice_extpara"]["multi_state_paras"]
    mt = pp["machine_type"]
    scale = ", ".join(
        f"{c['mesh_box_size_start']}–{c['mesh_box_size_end']} mm → {round(c['compensate_scale'] * 100, 2)}%"
        for c in ex["material_scale_coeffs"])

    machine = [
        it("machine", "机器型号", mt["name"], status=S_OFFICIAL),
        it("res", "分辨率 X×Y", f"{mt['res_x']} × {mt['res_y']}", "px", S_OFFICIAL),
        it("size", "成型尺寸 X×Y×Z", f"{mt['print_xsize']} × {mt['print_ysize']} × {mt['print_zsize']}", "mm", S_OFFICIAL),
        it("xy_pixel", "XY 像素", round(mt["xy_pixel"], 2), "µm", S_OFFICIAL),
        it("mirror", "镜像", "LCD_mirror", status=S_GUIDE, src="guide", note="pp1m 里 rotate_z=180，镜像字段未直接给出"),
        it("max_aa", "机器支持最高抗锯齿", mt["max_samples"], "", S_OFFICIAL),
    ]
    resin = [
        it("resin_type", "树脂类型", "ABS-Like", status=S_SLICED),
        it("resin_name", "树脂名称", "ELEGOO ABS-Like 3.0+", status=S_SLICED, note=f"切片中的预设名：{r['property']['name']}"),
        it("density", "树脂密度", 1.13, "g/ml", S_GUIDE, "guide",
           note="只影响用量估算",
           alts=[alt(r["property"]["density"], S_SLICED, "pp1m", "切片预设里是从 Anycubic 标准树脂复制来的默认值")]),
        it("price", "树脂价格", 21.99, "$/kg", S_GUIDE, "guide",
           alts=[alt(r["property"]["price"], S_SLICED, "pp1m", "默认值，未改")]),
        it("light_curve", "穿透深度曲线", "沿用 Anycubic 标准树脂曲线（9000 光强，25℃ 系数 197.78/1803.2）", "",
           S_GUIDE, "pp1m", note="切片预设复制自 Anycubic standard resin，并非 ABS-Like 3.0+ 专属曲线；只在智能/自动曝光时有用"),
    ]
    layer = [
        it("zthick", "层厚", round(sp["zthick"], 3), "mm"),
        it("bott_layers", "底层数", sp["bott_layers"], "层"),
        it("exposure", "正常曝光（灰/白/米/透色）", round(sp["exposure_time"], 2), "s",
           note="当前切片实际用值；ELEGOO 同类机型 ABS-Like 3.0+ 区间 2.8–3.2 s（Saturn 4 Ultra 16K 为 2.3–2.8）。必须打曝光测试卡确认",
           alts=[alt(3.0, S_GUIDE, "guide", "指南建议值（ELEGOO 同类机型区间中值）")]),
        it("bott_time", "底层曝光", round(sp["bott_time"], 1), "s",
           note="冬天/室温低于 25℃ 指南建议加到 35 s",
           alts=[alt(pp["factory_resin"]["slicepara"]["bott_time"], S_OFFICIAL, "pp1m",
                     "Anycubic 出厂“标准树脂”预设值（不是 ABS-Like），仅作对照")]),
        it("transition", "过渡层数 / 类型", f"{ex['transition_layercount']} 层 / 线性", "",
           note="pp1m 每层曝光从 30 s 线性降到 2.8 s（每层 −1.7 s）"),
        it("off_time", "灯灭延迟", sp["off_time"], "s"),
        it("bott_off_time", "底层灯灭延迟", sp["bott_off_time"], "s"),
        it("wait", "抬升前/后等待（普通层、底层）", "0 / 0 / 0 / 0", "s"),
    ]
    b0, b1, n0, n1 = ms["bott_0"], ms["bott_1"], ms["normal_0"], ms["normal_1"]
    lift = [
        it("bott_seg_near", "底层·近膜段（第1段）", f"{b0['height']} mm，抬 {mmps_to_mmmin(b0['up_speed'])} / 回 {mmps_to_mmmin(b0['down_speed'])}", "mm/min",
           note="ChiTuBox 回程填写顺序是先远段后近段：底层回程填 180 → 6"),
        it("bott_seg_far", "底层·远段（第2段）", f"{b1['height']} mm，抬 {mmps_to_mmmin(b1['up_speed'])} / 回 {mmps_to_mmmin(b1['down_speed'])}", "mm/min"),
        it("norm_seg_near", "普通层·近膜段（第1段）", f"{n0['height']} mm，抬 {mmps_to_mmmin(n0['up_speed'])} / 回 {mmps_to_mmmin(n0['down_speed'])}", "mm/min",
           note="离膜段抬升不要超过 90 mm/min（指南）；回程填 360 → 180"),
        it("norm_seg_far", "普通层·远段（第2段）", f"{n1['height']} mm，抬 {mmps_to_mmmin(n1['up_speed'])} / 回 {mmps_to_mmmin(n1['down_speed'])}", "mm/min"),
        it("max_acc", "最大加速度 / 智能模式", f"{ex['max_acceleration']} / intelli_mode={ex['intelli_mode']}", ""),
    ]
    adv = [
        it("anti", "抗锯齿", sp["anti_count"], "级",
           note=f"切片里 blur_level={sp['blur_level']}、gray_level={sp['gray_level']}",
           alts=[alt(16, S_GUIDE, "guide", "指南建议拉到最高档（Anycubic 出厂预设是 16）")]),
        it("pwm", "光强 PWM / 底层 PWM / 图片灰度", "255 / 255 / 255", "", S_GUIDE, "guide"),
        it("shrink", "收缩补偿（按模型尺寸分档）", scale, "",
           note="手办分件多在 60–90 mm → 100.4%；开启后先打桩孔试配合，再决定是否保留"),
        it("tol", "公差补偿 / 底部公差补偿 / 蒙版", "都不勾", "", S_GUIDE, "guide"),
        it("env", "环境温度", "25–30", "℃", S_OFFICIAL, "elegoo"),
    ]
    return {
        "id": "p1max_elegoo_abs3plus_005_light",
        "machine": "Anycubic Photon P1 Max",
        "resin": "ELEGOO ABS-Like 3.0+",
        "variant": "0.05 mm · 灰/白/米/透色（当前在用）",
        "layer_height": 0.05,
        "colors": ["灰", "白", "米", "透明", "黄", "蓝"],
        "slicer": "CHITUBOX 1.2.3",
        "summary": "你在 2026-12-03 实际切片导出过这套（UMesh_zuomawei6_1）。尚无打印成功/失败记录。",
        "sections": [
            {"name": "机器", "items": machine},
            {"name": "树脂", "items": resin},
            {"name": "层与曝光", "items": layer},
            {"name": "抬升 / 回程（两段式）", "items": lift},
            {"name": "高级", "items": adv},
        ],
        "default_support": "qq_dage",
        "color_default": True,
        "calibration": [
            "曝光测试卡（RERF / Ameralabs Town / Cones）：2.6 s 起每档 +0.2 s 到 3.4 s，取细节清晰不发胖的一档",
            "收缩补偿 100.4% 下打一对方桩方孔，按实测再调 ±0.1%",
            "室温 25–30 ℃；冬天底层曝光加到 35 s",
        ],
    }


def variant(base, vid, vname, overrides, summary, layer_height=None, colors=None):
    p = copy.deepcopy(base)
    p["id"], p["variant"], p["summary"] = vid, vname, summary
    if layer_height:
        p["layer_height"] = layer_height
    if colors:
        p["colors"] = colors
    for sec in p["sections"]:
        for i in sec["items"]:
            if i["key"] in overrides:
                o = overrides[i["key"]]
                i.update(o)
                if "alternatives" not in o:
                    i.pop("alternatives", None)
    return p


def build_supports():
    qq = {
        "id": "qq_dage",
        "name": "qq大哥支撑（ChiTuBox 填写值）",
        "applies_to": "P1 Max 指南默认支撑；从 .pwss 换算，ChiTuBox 字段名各版本略有差别",
        "status_note": "原 .pwss 文件已找不到，数值来自指南转述；未见打印验证记录",
        "sections": [
            {"name": "顶部（接触模型）", "items": [
                it("top_shape", "接触形状", "圆锥（不用球形）", "", S_GUIDE, "guide_pwss", "topBallContact=false"),
                it("top_d", "接触直径", 0.3, "mm", S_GUIDE, "guide_pwss", "topContactWidth 0.31"),
                it("top_depth", "接触深度", 0.3, "mm", S_GUIDE, "guide_pwss"),
                it("top_len", "连接长度", 2.4, "mm", S_GUIDE, "guide_pwss"),
                it("top_up", "上端直径", "0.25–0.3", "mm", S_GUIDE, "guide_pwss", "topTopWidth 0.25"),
                it("top_down", "下端直径", 0.8, "mm", S_GUIDE, "guide_pwss"),
            ]},
            {"name": "中部（主杆/分支）", "items": [
                it("mid_shape", "形状", "圆柱（16 边）", "", S_GUIDE, "guide_pwss"),
                it("mid_d", "直径", 0.8, "mm", S_GUIDE, "guide_pwss"),
                it("mid_angle", "最大分支角度", 45, "°", S_GUIDE, "guide_pwss"),
                it("mid_branch", "树状最大分支数", 8, "", S_GUIDE, "guide_pwss"),
            ]},
            {"name": "底部（平台端）", "items": [
                it("bot_shape", "接触形状", "圆锥台 / 圆盘", "", S_GUIDE, "guide_pwss"),
                it("bot_d", "接触直径", 4.4, "mm", S_GUIDE, "guide_pwss", "pltRadius 2.2"),
                it("bot_h", "接触厚度", 1, "mm", S_GUIDE, "guide_pwss"),
            ]},
            {"name": "落在模型上的支撑", "items": [
                it("btm_shape", "接触形状", "圆锥", "", S_GUIDE, "guide_pwss"),
                it("btm_d", "接触直径", 0.4, "mm", S_GUIDE, "guide_pwss"),
                it("btm_depth", "接触深度", 0.2, "mm", S_GUIDE, "guide_pwss"),
                it("btm_len", "连接长度", 2.4, "mm", S_GUIDE, "guide_pwss"),
            ]},
            {"name": "底座 Raft", "items": [
                it("raft", "启用 / 厚度", "是 / 0.4", "mm", S_GUIDE, "guide_pwss"),
                it("raft_off", "外扩偏移 / 斜边角", "2 mm / 60°", "", S_GUIDE, "guide_pwss"),
                it("raft_hole", "排液孔", "开，孔半径 2 mm", "", S_GUIDE, "guide_pwss"),
            ]},
            {"name": "加强杆（横撑）", "items": [
                it("cross", "启用 / 直径 / 角度", "是 / 0.8 mm / 45°", "", S_GUIDE, "guide_pwss"),
                it("cross_h", "起始高度 / 间隔", "2.5 / 2", "mm", S_GUIDE, "guide_pwss"),
            ]},
            {"name": "自动支撑", "items": [
                it("auto_angle", "角度阈值", 60, "°", S_GUIDE, "guide_pwss"),
                it("auto_dist", "支撑间距", 2.5, "mm", S_GUIDE, "guide_pwss"),
                it("auto_density", "密度", "70–80（生成后看间距≈2.5 mm 再调）", "%", S_GUIDE, "guide", "指南推测值"),
                it("auto_lowest", "孤岛/最低点加强间距", 1.2, "mm", S_GUIDE, "guide_pwss"),
                it("auto_horiz", "水平面加强间距", 2.5, "mm", S_GUIDE, "guide_pwss"),
                it("auto_border", "边缘偏移", 0.5, "mm", S_GUIDE, "guide_pwss"),
                it("auto_hollow", "空心内部加支撑", "关", "", S_GUIDE, "guide_pwss"),
                it("auto_short", "过短支撑剔除", "< 0.5 mm 删除", "", S_GUIDE, "guide_pwss"),
            ]},
        ],
    }

    with open(SRC_CFGX, encoding="utf-8") as f:
        c = json.load(f)
    s = c["support"][0]
    t, m, b, rf, g = (s["top_support"], s["middle_support"], s["bottom_support"], s["raft_support"],
                      s["support_general_para"])
    v = lambda d, k: d[k]["currentvalue"]  # noqa: E731
    SC = "已用于切片"  # 这是你保存过的预设，但没有打印记录
    sh_note = "形状编码含义来自分析报告的解读，未核对软件"
    cap = {
        "id": "capillary",
        "name": "毛细支撑（Photon Workshop 预设）",
        "applies_to": "原为 Anycubic Photon Mono M7 Pro 保存的支撑预设；接触头 0.25 mm，痕迹极小，适合面部/细节件",
        "status_note": "数值直接读自 .cfgx；用在 P1 Max 上未验证。风险：大悬空面可能脱落（报告建议局部加中型支撑或密度 60–70%）",
        "sections": [
            {"name": "顶部接触", "items": [
                it("tip_shape", "接触头形状编码", v(t, "supporttouchtipshape"), "", SC, "cfgx", "报告解读为 1=球形；" + sh_note),
                it("tip_d", "接触头直径", v(t, "supporttouchtipdiameter"), "mm", SC, "cfgx"),
                it("tip_depth", "嵌入深度", v(t, "supporttiptouchdepth"), "mm", SC, "cfgx"),
                it("tip_up", "Tip 上/下端直径", f"{v(t, 'supporttipupdiameter')} / {v(t, 'supporttipdowndiameter')}", "mm", SC, "cfgx"),
                it("tip_len", "Tip 长度", v(t, "supporttiplength"), "mm", SC, "cfgx"),
            ]},
            {"name": "中柱", "items": [
                it("mid_d", "中柱直径（主/次）", f"{v(m, 'supportmiddlediameter')} / {v(m, 'supportmiddlediameter2')}", "mm", SC, "cfgx"),
                it("mid_angle", "最大连接角", v(m, "supportmiddlemaxconnectangle"), "°", SC, "cfgx"),
                it("sp_d", "小支柱直径 / 接触直径", f"{v(m, 'supportmiddlesmallpillardiameter')} / {v(m, 'supportmiddlesmallpillartouchdiameter')}", "mm", SC, "cfgx"),
                it("sp_depth", "小支柱上/下接触深度", f"{v(m, 'supportmiddlesmallpillaruppercontactdepth')} / {v(m, 'supportmiddlesmallpillarlowercontactdepth')}", "mm", SC, "cfgx"),
            ]},
            {"name": "底部", "items": [
                it("bot_d", "底盘直径 / 厚度", f"{v(b, 'supportbottomdiameter')} / {v(b, 'supportbottomthickness')}", "mm", SC, "cfgx"),
                it("tail_d", "落模型接触直径 / 深度", f"{v(b, 'supporttouchtaildiameter')} / {v(b, 'supporttailtouchdepth')}", "mm", SC, "cfgx"),
            ]},
            {"name": "底筏 Raft", "items": [
                it("raft_t", "厚度 / 高度", f"{v(rf, 'raftthickness')} / {v(rf, 'raftheight')}", "mm", SC, "cfgx", "大底面模型报告建议加厚到 0.6–0.8"),
                it("raft_a", "斜角 / 面积比", f"{v(rf, 'raftangle')}° / {v(rf, 'raftarearatio')}%", "", SC, "cfgx"),
            ]},
            {"name": "自动支撑", "items": [
                it("density", "支撑密度", v(g, "supportdensity"), "%", SC, "cfgx"),
                it("angle", "自动支撑角度", v(g, "autosupportangle"), "°", SC, "cfgx"),
                it("tipdist", "接触点间距", v(g, "touchtipdistance"), "mm", SC, "cfgx", "悬臂 >20 mm 报告建议降到 1.5–2.0"),
                it("zlift", "支撑模式 Z 抬升", v(g, "zliftheightinsupportmode"), "mm", SC, "cfgx"),
                it("minlen", "最短支撑长度", v(g, "supportlengthmin"), "mm", SC, "cfgx"),
                it("cross", "横撑：启用 / 直径 / 宽度", f"{v(g, 'supportcrossenable')} / {v(g, 'supportcrossdiameter')} / {v(g, 'supportcrosswidth')}", "", SC, "cfgx"),
                it("margin", "离边距 / 离模型距离", f"{v(g, 'supportmarginfromedge')} / {v(g, 'supportspacingfrommodel')}", "mm", SC, "cfgx"),
                it("inshell", "内壳支撑", v(g, "supportinshellenable"), "", SC, "cfgx", "关闭；密闭腔体要打孔"),
                it("avoidholes", "自动避孔", v(g, "autoSupportAvoidHoles"), "", SC, "cfgx"),
                it("adsorb", "吸附：直接/双点/小支柱/自动吸附", f"{v(g, 'directAdsorb')}/{v(g, 'doublePointAdsorb')}/{v(g, 'littlePillarAdsorb')}/{v(g, 'autoSnapping')}", "", SC, "cfgx"),
                it("enh", "增强自动支撑模式", v(g, "enhancedAutoSupportMode"), "", SC, "cfgx"),
            ]},
        ],
    }
    return [qq, cap]


def build_elegoo():
    import openpyxl
    wb = openpyxl.load_workbook(SRC_XLSX, data_only=True, read_only=True)
    ws = wb.worksheets[0]
    out = []
    for r in ws.iter_rows(min_row=3, values_only=True):
        if not r[0]:
            continue
        cell = lambda x: (str(x).strip() if x is not None else "")  # noqa: E731
        out.append({
            "machine": " ".join(cell(r[0]).split()),
            "resin": " ".join(cell(r[1]).split()),
            "note": " ".join(cell(r[2]).split()),
            "color": cell(r[3]),
            "bottom_exposure_s": cell(r[4]),
            "exposure_s": cell(r[5]),
            "layer_mm": cell(r[6]),
            "lift_mm": cell(r[7]),
            "lift_speed_mm_min": cell(r[8]),
            "retract_speed_mm_min": cell(r[9]),
            "rest_after_retract_s": cell(r[10]),
        })
    return out


def main():
    os.makedirs(DATA, exist_ok=True)
    pp = parse_pp1m(SRC_PP1M)
    base = build_p1max_abs(pp)
    dark = variant(base, "p1max_elegoo_abs3plus_005_dark", "0.05 mm · 黑/半透明",
                   {"exposure": {"value": 3.3, "status": S_GUIDE, "source": "guide", "label": "正常曝光（黑/半透明）",
                                 "note": "指南值；ELEGOO 同类机型黑色 3–3.5 s。需曝光测试"},
                    "bott_time": {"value": 32, "status": S_GUIDE, "source": "guide"},
                    "transition": {"note": "15 层线性，从底层曝光过渡到正常曝光"}},
                   "黑/半透明需要更长曝光：曝光/底层只有指南推算值；其余参数与「当前在用」档相同。",
                   colors=["黑", "半透明", "烟黑"])
    dark["color_default"] = False
    fine = variant(base, "p1max_elegoo_abs3plus_003", "0.03 mm · 细节件",
                   {"zthick": {"value": 0.03, "status": S_GUIDE, "source": "guide"},
                    "exposure": {"value": 3.0, "status": S_GUIDE, "source": "guide_pwsr", "label": "正常曝光（浅色；黑色 3.2）",
                                 "note": "指南称来自 Anycubic 官方 pwsr 曲线；黑色 3.2 s。原文件已找不到"},
                    "bott_time": {"value": 30, "status": S_GUIDE, "source": "guide"},
                    "transition": {"note": "15 层线性，从底层曝光过渡到正常曝光"}},
                   "细节件方案：层厚/曝光只有指南值，尚未切片或打印验证；其余参数与「当前在用」档相同。", layer_height=0.03)
    fine = variant(fine, fine["id"], fine["variant"], FINE_003_VERIFIED, FINE_003_SUMMARY)
    fine["calibration"] = FINE_003_CALIB
    profiles = {"sources": SOURCES, "profiles": [base, dark, fine],
                "troubleshooting": [
                    {"symptom": "掉板 / 粘在离型膜", "fix": "底层曝光 +5 s；检查室温；底层第 1 段抬升保持 6 mm/min"},
                    {"symptom": "细节发胖 / 孔变小", "fix": "正常曝光 −0.2 s"},
                    {"symptom": "细柱断 / 层纹开裂 / 支撑断", "fix": "正常曝光 +0.2 s；普通层第 1 段抬升降到 60–75 mm/min"},
                    {"symptom": "桩孔太紧", "fix": "收缩补偿降 0.1%，或模型加大公差"},
                    {"symptom": "支撑脱落（大悬空面）", "fix": "局部加中型支撑或密度提到 60–70%；接触点间距降到 1.5–2.0 mm"},
                    {"symptom": "底筏翘边", "fix": "底筏加厚到 0.6–0.8 mm"},
                    {"symptom": "内部积液 / 空腔开裂", "fix": "抽壳件打排液孔；注意大件抽壳后内部悬空易塌"},
                    {"symptom": "打印太慢", "fix": "可提高第 2 段速度，但近膜第 1 段不要超过 90 mm/min"},
                ],
                "unreadable": [
                    {"path": r"*.ctp_2", "reason": "ChiTuBox 自动存档为二进制项目格式，首尾 4 MB 内找不到可读参数，未解析"},
                    {"path": r"abslike3.0+.pwsr / qq大哥支撑 .pwss", "reason": "指南引用的原文件已不存在，只能用指南转述值"},
                ]}
    with open(os.path.join(DATA, "profiles.json"), "w", encoding="utf-8") as f:
        json.dump(profiles, f, ensure_ascii=False, indent=1)
    with open(os.path.join(DATA, "supports.json"), "w", encoding="utf-8") as f:
        json.dump(build_supports(), f, ensure_ascii=False, indent=1)
    eg = build_elegoo()
    with open(os.path.join(DATA, "elegoo_reference.json"), "w", encoding="utf-8") as f:
        json.dump(eg, f, ensure_ascii=False, indent=0)
    pf = os.path.join(DATA, "prints.json")
    if not os.path.exists(pf):
        with open(pf, "w", encoding="utf-8") as f:
            json.dump([], f)
    print(f"profiles: {len(profiles['profiles'])}, supports: 2, elegoo rows: {len(eg)}")


if __name__ == "__main__":
    main()
