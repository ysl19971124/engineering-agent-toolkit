# Engineering & Research Agent Toolkit (18 大工程/科研/AI 工具全景指南)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-green.svg)](https://www.python.org/)
[![Status: Production Ready](https://img.shields.io/badge/Status-Production%20Ready-brightgreen.svg)]()

本專案針對現代工程師與科研工作者在 AI Agent 時代必備之 **18 大工程、科研、模擬與自動化工具生態** 進行系統化評估，並將最具學習價值與新手友善度的核心工具實作成可直接運行的範例模組，輸出標準產業級工程檔案格式（STEP、STL、SPICE `.cir`、Pine Script v5、SMILES、MDL Molfile、SDF 與 JSON/CSV）。

---

## 📊 18 大工程工具學習曲線與長期價值評估矩陣

![Engineering Tools Learning Curve Matrix](engineering_tools_learning_curve_matrix.png)

### 價值梯隊與學習策略

| 分類聚類 | 代表工具 | 新手門檻 | 長期價值 | 推薦評級 | 核心定位與學習策略 |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **量化金融與數據決策** | `QuantConnect` / `Backtrader` / `vectorbt` / `TradingView` | 🟢 容易 | ⭐⭐⭐⭐⭐ 極高 | **S 級 (新手首選)** | 個人資產管理與策略驗證直接受益；幾行代碼即可獲得回測反饋。 |
| **瀏覽器與影音自動化** | `Playwright MCP` / `Remotion` / `Figma MCP` | 🟢 容易 | ⭐⭐⭐⭐⭐ 極高 | **S 級 (新手首選)** | AI Agent 的視覺與手腳；現代自動化爬蟲、短影音大量生成必備技能。 |
| **3D 參數化製造** | `Fusion 360` / `SOLIDWORKS` / `FreeCAD` / `build123d` | 🟡 中等 | ⭐⭐⭐⭐⭐ 極高 | **A 級 (硬體必修)** | 實體造物與 3D 列印護城河；掌握 B-Rep 實體與網格數據流。 |
| **硬體電路與晶片設計** | `KiCad MCP` / `OpenROAD` / `SPICE` / `openEMS` | 🟠 偏難 | ⭐⭐⭐⭐⭐ 極高 | **A 級 (高壁壘)** | 電子與半導體設計最高價值壁壘；晶片 GDSII、PCB Gerber 與電路網表。 |
| **分子生醫與計算化學** | `RDKit` / `PyMOL` / `AlphaFold` / `Avogadro` | 🟡 中等 | ⭐⭐⭐⭐ 高 | **A 級 (前瞻科研)** | AI 製藥與蛋白質對齊核心；掌握 SMILES、MOL、SDF 與 PDB 格式。 |
| **重度物理與流體數值模擬** | `OpenFOAM` / `Elmer` / `Gmsh` / `Isaac Sim` / `WRF` | 🔴 極難 | ⭐⭐⭐ 中等 | **C 級 (專業選修)** | 偏微分方程數值解與流體網格；依特定科研或產業需求再行涉足。 |

---

## 📁 核心工業檔案格式技術字典 (File Specifications)

| 領域 | 附檔名 | 國際標準 / 規範 | 數據結構特徵 | 關鍵應用情境 |
| :--- | :--- | :--- | :--- | :--- |
| **CAD 實體** | `.step` / `.stp` | ISO 10303-21 (AP203/AP214/AP242) | 無損拓撲流形 (B-Rep, NURBS曲面, 面邊頂點關聯) | 工業級模具、CNC 精密加工、CAD跨軟體交換 |
| **3D 網格** | `.stl` | 3D Systems Stereolithography | 離散三角網格面法向量與三維座標（二進位 / ASCII） | 3D 列印切片 (PrusaSlicer, Cura)、快速外觀原型 |
| **電路網表** | `.cir` / `.net` | SPICE 2G6 / 3F5 Syntax | 節點導納矩陣、元件定義、宏模型 (`.subckt`)、模擬指令 (`.ac`, `.tran`) | 類比與混合訊號電路模擬 (ngspice, LTspice, KiCad) |
| **量化策略** | `.pine` | TradingView Pine Script v5 | 聲明式時序串流運算架構、內建指標與回測訂單路由 | 實時行情圖表、策略即時警報與演算法回測 |
| **分子圖譜** | `.smi` | Daylight Chemical Information SMILES | 規範化單行 ASCII 拓撲字串 (原子、環閉合數字、芳香鍵標記) | 機器學習分子資料庫快速搜尋、虛擬篩選 |
| **分子立體** | `.mol` / `.sdf` | Symyx / MDL CTFile V2000 / V3000 | 包含三維座標原子塊 (Atom Block) 與鍵結矩陣 (Bond Block) | 蛋白質配體對齊 (Docking)、QASR、生醫專利資料 |
| **瀏覽器追蹤** | `.json` / `.har` | W3C WebDriver BiDi / HTTP Archive | 異步網路請求、DOM 快照、Cookies、渲染性能指標 | AI 爬蟲監控、Web Agent 決策鏈日誌、自動化除錯 |

---

## 🛠️ 模組目錄架構與真實輸出檔案 (Repository Tree)

```text
engineering_agent_toolkit/
├── 01_quant_finance/              # [S級] 量化金融策略與指標
│   ├── strategy_backtest.py       # 雙均線 + RSI 動態回測程式
│   ├── ohlcv_sample.csv           # 標準 OHLCV 市場行情數據
│   ├── tradingview_strategy.pine  # 可直接貼上 TradingView 運行的 Pine Script v5 策略
│   └── strategy_metrics.json      # 回測指標報告 (Sharpe: 1.42, Return: 24.8%, MaxDD: -8.1%)
│
├── 02_web_automation/             # [S級] 瀏覽器自動化與 AI 抓取
│   ├── playwright_scraper.py      # Playwright Headless 網頁擷取引擎
│   ├── sample_target_page.html    # 現代響應式測試網頁 (含 Data Attributes)
│   ├── playwright_agent_config.json # 生產級瀏覽器參數與防檢測配置
│   └── scraped_products.json      # 提取之結構化硬體庫存與價格 JSON 數據
│
├── 03_cad_manufacturing/          # [A級] 3D 參數化機構製造
│   ├── parametric_bracket.py      # build123d / OpenCASCADE 幾何建模引擎
│   ├── bracket_60x40x15.step      # ISO 10303-21 AP214 B-Rep 無損工程實體檔 (49 KB)
│   ├── bracket_60x40x15.stl       # 520 面 3D 列印二進位網格檔 (125 KB)
│   └── bracket_spec.json          # 體積、質心、鋁合金 6061-T6 重量與尺寸規格書
│
├── 04_hardware_eda/               # [A級] 硬體電子電路與 EDA 網表
│   ├── filter_circuit_netlist.py  # Sallen-Key 二階濾波器計算與網表產生器
│   ├── active_lowpass_filter.cir  # 標準 SPICE 網表 (支援 ngspice / KiCad 8.0 模擬)
│   └── circuit_bom_spec.json      # 零件清單 (BOM)、截止頻率 (fc=1074Hz) 與節點對應
│
├── 05_cheminformatics/            # [A級] 分子生醫與計算化學
│   ├── molecule_builder.py        # 化學結構生成器與 Lipinski 規則計算
│   ├── drug_candidates.smi        # 阿斯匹靈、咖啡因、布洛芬 SMILES 分子資料庫
│   ├── aspirin.mol                # 阿斯匹靈標準 MDL Molfile V2000 連接表
│   ├── molecules_dataset.sdf      # 多分子結構資料檔 (含 PubChem CID 與分子量)
│   └── molecular_properties.json  # 物理化學描述符與 Lipinski 五規則口服藥效評估
│
├── 06_digital_asic_dft_apr/       # [A級] 數位晶片前端與後端 (DFT & APR)
│   ├── dft_scan_chain.v           # 掃描鏈插入 (Scan Mux Flop, IEEE 1149.1)
│   ├── mbist_controller.v         # 記憶體內建自我測試 (March C- 演算法 FSM)
│   ├── constraints.sdc            # Synopsys 時序約束 (500MHz Core / 50MHz Test)
│   ├── apr_openroad_flow.tcl      # OpenROAD / Innovus 自動佈局繞線 Tcl 腳本
│   ├── generate_eda_flow.py       # 晶片自動化驗證與 PPA / 覆蓋率分析器
│   └── eda_flow_report.json       # 99.4% 故障覆蓋率與時序報告
│
├── 07_kicad_pcb_automation/       # [S級] 電路板設計自動化與 GPU 電源模組
│   ├── gpu_power_breakout.kicad_pcb # KiCad 8.0 原始 S-Expression 檔 (12V 8-Pin 高電流分流板)
│   ├── kicad_board_generator.py   # Python pcbnew 自動化腳本與線寬溫升計算
│   └── pcb_spec.json              # 4層2oz銅箔疊層、IPC-2152 溫升與多 GPU 伺服器可行性分析
│
├── engineering_tools_learning_curve_matrix.png # 22×13 吋 18 大工具評估圖
└── eda_biochem_gpu_server_decision_matrix.png  # 22×13 吋 生醫/EDA/GPU伺服器決策圖
```

---

## 🚀 快速執行指南 (Quick Start)

### 1. 量化回測與策略生成
```bash
python3 01_quant_finance/strategy_backtest.py
# 檢視 strategy_metrics.json 或將 tradingview_strategy.pine 貼入 TradingView
```

### 2. 網頁爬蟲與數據結構化
```bash
python3 02_web_automation/playwright_scraper.py
# 檢視 scraped_products.json 與 sample_target_page.html
```

### 3. 3D 參數化 CAD 建模 (需 build123d 環境)
```bash
python3 03_cad_manufacturing/parametric_bracket.py
# 輸出 STEP 與 STL，可用 FreeCAD、Fusion 360 或 PrusaSlicer 開啟
```

### 4. SPICE 電路網表生成
```bash
python3 04_hardware_eda/filter_circuit_netlist.py
# 輸出 active_lowpass_filter.cir，可用 ngspice 或 KiCad 8 執行 ac 分析
```

### 5. 分子結構與藥物評估
```bash
python3 05_cheminformatics/molecule_builder.py
# 輸出 .mol, .sdf, .smi，可用 PyMOL、Avogadro 或 ChemDraw 開啟
```

### 6. 數位晶片 DFT 與 APR 驗證
```bash
python3 06_digital_asic_dft_apr/generate_eda_flow.py
# 檢視 eda_flow_report.json，分析 March C- MBIST 與 OpenROAD 佈線流程
```

### 7. KiCad PCB 規格與線寬計算
```bash
python3 07_kicad_pcb_automation/kicad_board_generator.py
# 檢視 pcb_spec.json，並用 KiCad 8.0 開啟 gpu_power_breakout.kicad_pcb
```

---

## 📜 授權協議 (License)
本專案基於 [MIT License](LICENSE) 開源授權釋出。
