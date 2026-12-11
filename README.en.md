[简体中文](README.md) | **English** | [日本語](README.ja.md)

# Resin Params (树脂参数库)

A notebook for resin (MSLA) 3D printing parameters. It gathers resin and slicer settings scattered across slice files, setup guides and vendor tables into structured data, lets you look up recommended settings by **printer + resin**, logs the result of every print, and shows past successful values and failure reasons right next to the recommendation.

![screenshot](docs/screenshot-en.png)

## Features

- **Lookup**: enter printer and resin (optionally layer height and colour) to see every parameter of the matching profile: value, status, source, and differing values from other sources
- **Every value has a source and a status**: *used in a slice* (appeared in a slice file you actually exported) / *vendor official* / *unverified* (only from a guide or a conversion)
- **Print log**: reads CHITUBOX `.pp1m` slice files and fills in printer, layer height, exposure and bottom exposure; then pick the result, failure reasons, photos and notes
- **History feeds the recommendation**: shows the last successful values and warns when they differ from the profile; failure reasons are counted and paired with troubleshooting tips (e.g. plate adhesion failure → bottom exposure +5 s)
- **Support settings**: full parameter sets for two support presets (incl. a Photon Workshop `.cfgx` preset)
- **ELEGOO official table**: all 2,998 rows of ELEGOO's official resin settings table, filterable by printer and resin, as a reference for similar machines
- **Three languages**: Simplified Chinese / English / Japanese. Switch at the bottom of the sidebar; follows your system language by default and remembers your choice. Parameter notes, calibration steps and troubleshooting tips are translated too. Print records are always stored the same way, so switching languages never affects existing data

The bundled profiles are for **Anycubic Photon P1 Max + ELEGOO ABS-Like 3.0+** (0.05 mm light colours / 0.05 mm black & translucent / 0.03 mm fine detail). The 0.03 mm profile was checked with a Cones of Calibration exposure test; verify the others with an exposure test before relying on them.

## Download

Get `ResinParams-v*-win64.zip` from [Releases](https://github.com/regdiliKUN/resin-params/releases), unzip it and run `树脂参数库.exe`.

- No Python needed. The window uses the Edge WebView2 runtime that ships with Windows 10/11
- On first run a `data\` folder is created next to the exe; print logs and profiles live there. The "Open data folder" button at the bottom of the sidebar opens it. **Copy that folder to back up**
- When upgrading, copy the old `data\` folder next to the new exe to keep your records

## Run from source

Requires Python 3.10+ and `pywebview`:

```powershell
pip install pywebview
```

```powershell
python desktop.py
```

`python app.py` opens it in your browser instead. Command line:

```powershell
python app.py query "P1 Max" "ABS" --layer 0.05
```

```powershell
python app.py history
```

### Build

```powershell
python -m PyInstaller 树脂参数库.spec --noconfirm
```

Rebuilding wipes `dist\树脂参数库\`, including its `data\` folder (your print log). Back it up first.

### Editing profiles

`build_data.py` generates the profiles from raw sources (slice files, setup guide, ELEGOO xlsx, support presets). The raw sources are not published; put them in a `sources\` folder to rebuild. The processed `data\` folder works as is.

## Troubleshooting

- **Window freezes ("Not Responding") after a few scrolls**: a v1.0.0 bug fixed since v1.0.1 (the window object was stored on the pywebview `js_api` object, and walking the native form from a background thread deadlocked with the UI thread). Please update
- **Diagnosing hangs**: set the environment variable `RESIN_DIAG=<file path>` before starting the exe; every 3 seconds the stacks of all threads are written to that file

## Data sources

- `data/elegoo_reference.json` is imported from ELEGOO's published resin settings table (ELEGOO resin settings on Mars / Saturn / Jupiter Series (official), 2026-10-15). It belongs to ELEGOO and is provided for reference only; it does not include the P1 Max
- Other values come from the author's own slice files, setup guide and print tests

All values are for reference only. Resin batch, temperature and screen ageing all change the results, so trust your own exposure test.

## License

[MIT](LICENSE)
