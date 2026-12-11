**简体中文** | [English](README.en.md) | [日本語](README.ja.md)

# 树脂参数库 Resin Params

光固化（树脂）3D 打印的参数本子：把散落在切片文件、填写指南、厂商参数表里的树脂和切片参数整理成结构化数据，按「机器 + 树脂」查推荐参数，记录每次打印的结果，下次查询时把历史成功值、失败原因一起列出来。

A Windows notebook for resin 3D printing parameters: look up recommended settings by printer + resin, log every print, and see past successes and failures next to the recommendation.

![screenshot](docs/screenshot.png)

## 功能

- **查询推荐**：输入机器、树脂（可再选层厚、颜色），列出参数档的每一项：值、状态、来源，以及其他来源给出的不同值
- **每个参数都标来源和状态**：已用于切片（在实际导出的切片文件里出现过）/ 厂商官方 / 未验证（只来自指南转述或换算）
- **记录打印**：读取 CHITUBOX 的 `.pp1m` 切片文件，自动填入机器、层厚、曝光、底层曝光；再选结果、失败原因，附照片和备注
- **历史影响推荐**：有成功记录时显示最近一次成功用的值，和推荐档不同时单独提醒；失败原因会统计次数并给出排障建议（例如掉板 → 底层曝光 +5 s）
- **支撑参数**：qq大哥支撑、毛细支撑（Photon Workshop `.cfgx` 预设）的完整参数
- **ELEGOO 官方表**：ELEGOO 官方树脂参数表全部 2998 行，可按机型、树脂筛选，当同类机型参考
- **界面三语**：简体中文 / English / 日本語，侧栏底部切换，默认跟随系统语言并记住选择；参数说明、校准步骤、排障建议也一并翻译。打印记录始终按中文存储，切换语言不影响已有数据

自带的参数档是 **Anycubic Photon P1 Max + ELEGOO ABS-Like 3.0+**（0.05 mm 浅色 / 0.05 mm 黑色半透明 / 0.03 mm 细节件三档）。其中 0.03 mm 档的曝光等参数经过 Cones of Calibration 曝光测试；其余值请先用曝光测试卡验证再使用。

## 下载使用

到 [Releases](https://github.com/regdiliKUN/resin-params/releases) 下载 `ResinParams-v*-win64.zip`，解压后双击 `树脂参数库.exe`。

- 不用装 Python。窗口由系统自带的 Edge WebView2 显示（Windows 10/11 一般已经装好）
- 第一次运行会在 exe 旁边生成 `data\` 文件夹，打印记录、参数都存在里面。侧栏底部「打开数据文件夹」可以直接打开它，**备份时复制这个文件夹即可**
- 升级新版本时，把旧版的 `data\` 文件夹复制到新版 exe 旁边，记录就会保留

## 源码运行

需要 Python 3.10+ 和 `pywebview`：

```powershell
pip install pywebview
```

```powershell
python desktop.py
```

`python app.py` 会改在浏览器里打开。命令行用法：

```powershell
python app.py query "P1 Max" "ABS" --layer 0.05
```

```powershell
python app.py log --pp1m "某模型.pp1m" --result 失败 --reason 掉板 --photo "照片.jpg" --note "左手掉了"
```

```powershell
python app.py history
```

`--result` 可选 成功 / 部分失败 / 失败；`--reason` 可以写多次。

### 打包

```powershell
pip install pyinstaller
```

```powershell
python -m PyInstaller 树脂参数库.spec --noconfirm
```

注意：重新打包会清空 `dist\树脂参数库\`，其中的 `data\`（打印记录）也会被删掉，打包前请先备份。

### 改参数档

参数档由 `build_data.py` 从原始资料生成（切片文件、填写指南、ELEGOO 官方表 xlsx、支撑预设）。原始资料不随仓库发布，要重建时放进 `sources\` 文件夹再运行 `python build_data.py`。`data\` 里已经是整理好的结果，不重建也能直接用。

## 常见问题

- **窗口滚几下就“未响应”**：v1.0.0 的问题，v1.0.1 起已修复（pywebview 的 `js_api` 对象里存了窗口对象，后台线程遍历原生窗体时和界面线程死锁）。请更新到最新版
- **排查卡死**：设置环境变量 `RESIN_DIAG=文件路径` 再启动 exe，会每 3 秒把所有线程的调用栈写进这个文件

## 数据来源

- `data/elegoo_reference.json` 导入自 ELEGOO 官方发布的树脂参数表（ELEGOO resin settings on Mars / Saturn / Jupiter Series (official)，2026-10-15 版），版权归 ELEGOO 所有，仅供参考；表中没有 P1 Max
- 其他参数来自作者自己的切片文件、填写指南和打印测试

参数仅供参考，不同批次树脂、温度、屏幕老化都会影响结果，请以自己的曝光测试为准。

## 许可

[MIT](LICENSE)
