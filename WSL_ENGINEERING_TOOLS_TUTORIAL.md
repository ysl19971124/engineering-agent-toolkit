# WSL 頂級工程與科研工具實戰教學 (Quick Start & Usage Guide)

本指南彙整已在您本地 WSL Linux 環境部署就緒之 **6 大 S/A 級頂級工程與科研工具**，包含數位晶片 EDA 合成與模擬、類比電路 SPICE、化學資訊學 RDKit、3D 參數化 CAD 與 Web Agent 自動化。

---

## 🛠️ 已部署工具環境速查表

| 工具分類 | 工具名稱 | 本機執行路徑 | 對應商業業界標竿 | 核心用途 |
| :--- | :--- | :--- | :--- | :--- |
| **數位 EDA 合成** | **`yosys`** | `/usr/bin/yosys` | Synopsys Design Compiler | Verilog RTL 邏輯閘級網表合成、面積與單元統計 |
| **數位 EDA 仿真** | **`iverilog`** | `/usr/bin/iverilog` | Synopsys VCS / Cadence Xcelium | IEEE 1364 Verilog 編譯、VVP 模擬與 VCD 波形檔產生 |
| **類比 EDA 模擬** | **`ngspice`** | `/usr/bin/ngspice` | Synopsys HSPICE / Cadence Spectre | 類比與混合訊號電路 AC 頻率響應、瞬態與工作點模擬 |
| **生醫分子化學** | **`rdkit`** | `/home/googler1124/codex_discord/venv` | ChemDraw / Schrödinger Suite | SMILES 分子解析、Lipinski 口服藥五規則、分子量與 LogP 計算 |
| **3D 參數化 CAD** | **`build123d`** | `/home/googler1124/codex_discord/venv` | Autodesk Fusion 360 / SolidWorks | Python 驅動 OpenCASCADE 核心，產出無損 B-Rep STEP 與 3D 列印 STL |
| **AI 網頁自動化** | **`playwright`** | `/home/googler1124/codex_discord/venv` | Selenium / Puppeteer | 無頭 Chromium 瀏覽器驅動、DOM 結構化抽取與 Web Agent 行為 |

---

## 📖 逐項工具實戰指令與教學範例

### 1. 數位晶片邏輯合成：`yosys`
- **功能**：將人類撰寫的 Verilog RTL 轉換為底層邏輯閘（Logic Gates: AND, OR, MUX, D-FF）。
- **實戰單行指令**：
  ```bash
  yosys -p "read_verilog /home/googler1124/engineering_agent_toolkit/06_digital_asic_dft_apr/dft_scan_chain.v; synth; stat"
  ```
- **執行結果解讀**：
  Yosys 會在終端輸出 `=== dft_scan_chain ===` 報表，列出合成後的暫存器數量（4 個 `$_DFF_PN0_`）、多工器數量（8 個 `$_MUX_`）與組合邏輯閘，證明 DFT 掃描鏈電路無語法瑕疵。

---

### 2. 數位邏輯仿真與測試：`iverilog`
- **功能**：編譯 Verilog 程式碼並執行 Testbench 測試驗證。
- **實戰步驟**：
  1. 編譯 Verilog 原始碼為 VVP 執行檔：
     ```bash
     iverilog -o sim.vvp /home/googler1124/engineering_agent_toolkit/06_digital_asic_dft_apr/dft_scan_chain.v
     ```
  2. 執行模擬：
     ```bash
     vvp sim.vvp
     ```
  3. 若有傾倒波形檔（`$dumpfile("wave.vcd"); $dumpvars(0);`），可在 Windows/WSL 中使用 `gtkwave wave.vcd` 檢視時序訊號波動。

---

### 3. 類比電路 SPICE 模擬：`ngspice`
- **功能**：執行電路交流頻寬分析（AC Analysis）、瞬態分析（Transient Analysis）與零極點計算。
- **實戰指令**：
  ```bash
  ngspice -b /home/googler1124/engineering_agent_toolkit/04_hardware_eda/active_lowpass_filter.cir
  ```
- **核心語法說明**：
  - `.ac dec 50 10 100k`：以十倍頻（decade）每階 50 點，分析 10Hz 至 100kHz 的波德圖（Bode Plot）。
  - `.tran 10u 10m`：以 10 微秒為步階，模擬 10 毫秒的真實交流正弦波濾波過程。

---

### 4. 生醫化學資訊學：`RDKit`
- **功能**：解析化學分子 SMILES，計算分子拓撲結構與口服藥性。
- **快速 Python 單行測試**：
  ```bash
  /home/googler1124/codex_discord/venv/bin/python -c "
  from rdkit import Chem
  from rdkit.Chem import Descriptors, Lipinski

  aspirin = Chem.MolFromSmiles('CC(=O)Oc1ccccc1C(=O)O')
  mw = Descriptors.MolWt(aspirin)
  logp = Descriptors.MolLogP(aspirin)
  hbd = Lipinski.NumHDonors(aspirin)
  hba = Lipinski.NumHAcceptors(aspirin)

  print(f'阿斯匹靈 (Aspirin) 分子量: {mw:.2f} g/mol')
  print(f'脂溶性 LogP: {logp:.2f}')
  print(f'氫鍵供體: {hbd}, 氫鍵受體: {hba}')
  print(f'符合 Lipinski 五規則: {mw < 500 and logp < 5 and hbd <= 5 and hba <= 10}')
  "
  ```
- **輸出範例**：
  ```text
  阿斯匹靈 (Aspirin) 分子量: 180.16 g/mol
  脂溶性 LogP: 1.31
  氫鍵供體: 1, 氫鍵受體: 4
  符合 Lipinski 五規則: True
  ```

---

### 5. 3D 參數化機械 CAD：`build123d`
- **功能**：用純 Python 代碼建構標準機械實體，自動匯出無損 `.step` 與 3D 列印 `.stl`。
- **實戰指令**：
  ```bash
  /home/googler1124/codex_discord/venv/bin/python /home/googler1124/engineering_agent_toolkit/03_cad_manufacturing/parametric_bracket.py
  ```
- **成果**：產出 60×40×15mm 帶 M8 沉頭孔與倒角之標準工業級支架。

---

### 6. AI 瀏覽器自動化：`playwright`
- **功能**：無頭瀏覽器爬蟲與動態網頁資料結構化擷取。
- **實戰指令**：
  ```bash
  python3 /home/googler1124/engineering_agent_toolkit/02_web_automation/playwright_scraper.py
  ```
- **成果**：自動分析 HTML DOM 節點，產出合規 `scraped_products.json` 資料集。

---

## 🎯 整合一鍵驗證腳本

專案根目錄已為您配置快捷驗證命令：
```bash
cd /home/googler1124/engineering_agent_toolkit
# 測試量化金融
python3 01_quant_finance/strategy_backtest.py
# 測試晶片前後端流程
python3 06_digital_asic_dft_apr/generate_eda_flow.py
# 測試電路板規格
python3 07_kicad_pcb_automation/kicad_board_generator.py
```
