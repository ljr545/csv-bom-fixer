# CSV BOM Fixer — Fix Excel Garbled Chinese/Unicode CSV Files (在线修复 Excel 打开 CSV 乱码)

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)
![Zero Dependencies](https://img.shields.io/badge/Dependencies-None%20(Stdlib%20Only)-brightgreen.svg)

> **[Try Free In-Browser CSV Fixer (Zero Upload)](https://ljr545.github.io/csv-bom-fixer/)** · **[Full Excel/CSV Merger + Conflict Auditor (Windows EXE $9)](https://payhip.com/b/C9X5O)** · **[Hire on Fiverr ($15+)](https://www.fiverr.com/jinyonggu/build-python-automation-scripts-for-excel-csv-and-pdf-files)**

## Why Does Excel Show Garbled Text (`å•†å“`) When Opening UTF-8 CSV Files?

Microsoft Excel on Windows assumes a `.csv` file without a Byte Order Mark (`EF BB BF`) uses your local ANSI codepage (such as GBK/CP936 or Windows-1252), turning UTF-8 Chinese, Japanese, Korean, or accented text into mojibake.

**CSV BOM Fixer** solves this with **zero third-party dependencies** (both a batch Python 3 CLI and a 100% client-side browser tool):
- **Auto-detects** UTF-8, UTF-8-BOM, GB18030/GBK, UTF-16 LE/BE, and Windows-1252.
- **Exports Excel-safe UTF-8-BOM + CRLF** (or clean UTF-8 without BOM + LF for Linux/Python pipelines).
- **Read-only source safety**: refuses to overwrite original files in place.
- **Batch directory mode**: converts an entire folder tree of `.csv` files in one command.

## Quick Start

```bash
# Fix a single CSV file for Excel
python csv_bom_fixer.py export.csv -o export_excel.csv

# Batch-fix an entire folder of CSVs (never overwrites originals)
python csv_bom_fixer.py ./raw_csvs -o ./excel_ready_csvs

# Run unit tests
python -m unittest discover -s tests -v
```

## Need Full Multi-File Excel/CSV Merging, Leading-Zero Protection & Conflict Isolation?

- **Windows Standalone EXE (No Python Required — $9 via Payhip / PayPal)**: https://payhip.com/b/C9X5O
- **MIT Open-Source Excel/CSV Merger (`BatchDesk Pro`)**: https://github.com/ljr545/batchdesk-pro
- **Custom Python Excel/CSV/PDF Automation on Fiverr (from $15)**: https://www.fiverr.com/jinyonggu/build-python-automation-scripts-for-excel-csv-and-pdf-files

---

## 中文说明

专门解决 **Windows 双击打开 CSV 文件中文乱码** 的零依赖批量修复工具（提供纯 Python 3 命令行脚本 + 100% 本地浏览器免安装版）：
- 自动识别 UTF-8、UTF-8-BOM、GB18030/GBK、UTF-16，一键批量转为 Excel 双击不乱码的 `UTF-8-BOM + CRLF` 格式，绝不覆盖原文件。
- 免费在线免上传版：https://ljr545.github.io/csv-bom-fixer/
- 如需批量合并多张 `.xlsx`/`.csv`、保留 `0001` 前导零并自动标红冲突单号：国内闲鱼搜「Excel批量合并去重工具Windows绿色免安装」（¥19.90），海外英文 EXE：https://payhip.com/b/C9X5O 。
