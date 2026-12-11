# -*- coding: utf-8 -*-
"""桌面版入口：在独立窗口（WebView2）里打开参数库，关窗即退出。

源码运行：python desktop.py
打包后：树脂参数库.exe（数据在 exe 旁边的 data\\ 文件夹）
"""
import json
import os
import shutil
import socket
import sys
import threading

import webview

import app

FROZEN = getattr(sys, "frozen", False)
EXE_DIR = os.path.dirname(sys.executable if FROZEN else os.path.abspath(__file__))
RES_DIR = getattr(sys, "_MEIPASS", EXE_DIR)


def setup_paths():
    data = os.path.join(EXE_DIR, "data")
    if FROZEN:
        # 第一次运行：把打包进去的初始数据复制出来（已有的文件不覆盖，打印记录不会丢）
        seed = os.path.join(RES_DIR, "seed_data")
        os.makedirs(data, exist_ok=True)
        for n in os.listdir(seed):
            dst = os.path.join(data, n)
            if not os.path.exists(dst):
                shutil.copy2(os.path.join(seed, n), dst)
    app.RES = RES_DIR
    app.DATA = data
    app.PRINTS = os.path.join(data, "prints.json")


class Api:
    """给网页调用的本地功能（选文件、用系统程序打开）。"""

    def __init__(self):
        self._window = None

    def pick_files(self, kind, multiple=False, lang="zh"):
        names = {"zh": ("切片文件", "图片", "所有文件"), "en": ("Slice files", "Images", "All files"),
                 "ja": ("スライスファイル", "画像", "すべてのファイル")}.get(lang) or ("切片文件", "图片", "所有文件")
        types = {
            "slice": (f"{names[0]} (*.pp1m;*.pwsz;*.pwmb;*.pm4u;*.pwma)", f"{names[2]} (*.*)"),
            "photo": (f"{names[1]} (*.jpg;*.jpeg;*.png;*.webp;*.bmp;*.gif)", f"{names[2]} (*.*)"),
        }.get(kind, (f"{names[2]} (*.*)",))
        r = self._window.create_file_dialog(webview.FileDialog.OPEN, allow_multiple=bool(multiple), file_types=types)
        return list(r or [])

    def open_path(self, path):
        if path and os.path.exists(path):
            os.startfile(path)
            return True
        return False

    def set_title(self, title):
        if title:
            self._window.set_title(str(title))
        return True

    def open_data_dir(self):
        os.startfile(app.DATA)
        return True


def free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p


def main():
    setup_paths()
    if os.environ.get("RESIN_DIAG"):  # 诊断：每 3 秒把所有线程调用栈写到文件（卡死时也能写）
        import faulthandler
        _f = open(os.environ["RESIN_DIAG"], "w", encoding="utf-8")
        faulthandler.dump_traceback_later(3, repeat=True, file=_f)
    port = free_port()
    srv = app.ThreadingHTTPServer(("127.0.0.1", port), app.H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()

    api = Api()
    win = webview.create_window("树脂参数库", f"http://127.0.0.1:{port}/", js_api=api,
                                width=1360, height=900, min_size=(1000, 680), background_color="#F4F5F8",
                                text_select=True)
    api._window = win
    icon = os.path.join(RES_DIR, "assets", "icon.ico")
    webview.start(gui="edgechromium", icon=icon if os.path.exists(icon) else None,
                  private_mode=False, storage_path=os.path.join(os.environ.get("LOCALAPPDATA", EXE_DIR), "ResinParams"))
    srv.shutdown()


if __name__ == "__main__":
    if "--selftest" in sys.argv:  # 打包后自检：python 环境、数据、接口
        setup_paths()
        out = {"data": app.DATA, "res": app.RES,
               "profiles": len(app.recommend("P1 Max", "ABS")["results"]),
               "index": os.path.exists(os.path.join(app.RES, "index.html")),
               "icon": os.path.exists(os.path.join(app.RES, "assets", "icon.png"))}
        with open(sys.argv[sys.argv.index("--selftest") + 1], "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False)
        sys.exit(0)
    main()
