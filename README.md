# ECG to HRV Analysis Pipeline

這是一個基於 Python 的生醫訊號處理專案，使用 `NeuroKit2` 函式庫將 ECG (心電圖) 訊號轉換為 HRV (心率變異度) 指標。專案包含訊號模擬、前處理（去噪、R-Peak 偵測）以及時域與頻域的特徵提取。

## 📋 功能

* **訊號模擬**：生成可客製化的 ECG 波形。
* **訊號前處理**：包含帶通濾波與 R-Peak 演算法。
* **HRV 計算**：輸出 SDNN, RMSSD, LF, HF, LF/HF 等關鍵指標。
* **視覺化**：繪製 Raw Signal, Cleaned Signal 與 Heart Rate 變化圖。

## ⚙️ 環境建置與安裝 (Windows)

本專案建議使用虛擬環境 (Virtual Environment) 以避免套件衝突。

### 1. 建立虛擬環境
在專案根目錄執行：
```powershell
python -m venv venv

```

### 2. 啟動虛擬環境

執行以下指令啟動 `venv`：

```powershell
.\venv\Scripts\activate

```

> **⚠️ 注意：權限錯誤 (SecurityError)**
> 如果遇到 `無法載入 ...\Activate.ps1` 錯誤，請執行以下指令開啟腳本權限（僅需執行一次）：
> ```powershell
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
> 
> ```
> 
> 
> 然後再次執行啟動指令。
> 成功後，終端機前方會出現 `(venv)` 字樣。

### 3. 安裝依賴套件



```powershell
pip install -r requirements.txt

```

---

## 🚀 執行方式

確保虛擬環境已啟動 `(venv)`，然後執行主程式：

```powershell
python ECG2HRV.py

```

程式執行後將會：

1. 跳出視窗顯示訊號處理圖表。
2. 關閉視窗後，於終端機印出 HRV 分析數據。

## 🛠️ 常見問題

* **ImportError: numpy.core.multiarray failed to import**
* 原因：NumPy 2.x 版本與 matplotlib/neurokit2 預編譯的二進位檔不相容。
* 解法：請降級 NumPy (`pip install "numpy<2.0"`).


* **TypeError: ecg_plot() got an unexpected keyword argument**
* 原因：NeuroKit2 版本更新導致 API 變動。
* 解法：移除 `ecg_plot` 中的 `sampling_rate` 參數。
