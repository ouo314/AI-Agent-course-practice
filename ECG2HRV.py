import neurokit2 as nk
import pandas as pd
import matplotlib.pyplot as plt

# 設定參數
DURATION = 120    # 模擬 2 分鐘的數據 (HRV 分析通常建議至少 1-5 分鐘)
SAMPLING_RATE = 1000 # 取樣率 1000Hz (高取樣率能提高 HRV 精度)

def main():
    # --- Step 1: 獲取數據 (這裡使用模擬數據，你之後可以替換成你的真實數據) ---
    print(f"正在模擬 {DURATION} 秒的 ECG 訊號...")
    ecg_signal = nk.ecg_simulate(duration=DURATION, sampling_rate=SAMPLING_RATE, heart_rate=70)

    # --- Step 2: 訊號處理 Pipeline (清潔 + R-Peak 偵測) ---
    # ecg_process 會自動執行：
    # 1. 濾波 (Cleaning)
    # 2. 偵測 R-Peak (Find Peaks)
    # 3. 計算心率 (Rate calculation)
    # 4. 評估訊號品質 (Signal Quality)
    signals, info = nk.ecg_process(ecg_signal, sampling_rate=SAMPLING_RATE)

    # signals 是一個 DataFrame，包含處理後的訊號、R-Peak 位置等
    # info 是一個 Dictionary，包含 R-Peak 的具體索引位置 (這對計算 HRV 很重要)
    
    # 視覺化檢查前 5 秒的處理結果 (確認 R-Peak 有抓對)
    nk.ecg_plot(signals[:SAMPLING_RATE*5]) # removed sampling_rate
    plt.show()

    # --- Step 3: 計算 HRV ---
    print("正在計算 HRV 指標...")
    
    # 使用 info['ECG_R_Peaks'] 來計算 HRV
    # 此函數會自動計算 Time Domain, Frequency Domain, 和 Non-linear 指標
    hrv_results = nk.hrv(info, sampling_rate=SAMPLING_RATE, show=True)
    
    # --- Step 4: 顯示結果 ---
    print("\n=== HRV 分析結果 (部分) ===")
    
    # 挑選幾個資工/生醫領域最看重的指標
    key_metrics = [
        'HRV_MeanNN',   # 平均 RR 間距 (ms)
        'HRV_SDNN',     # 整體變異度 (時域)
        'HRV_RMSSD',    # 副交感神經活性 (時域)
        'HRV_LF',       # 低頻功率 (頻域)
        'HRV_HF',       # 高頻功率 (頻域)
        'HRV_LFHF',     # 自律神經平衡指標 (頻域)
    ]
    
    # 轉置 DataFrame 以方便閱讀
    print(hrv_results[key_metrics].T)
    
    # 如果你想看所有指標，可以直接 print(hrv_results)

if __name__ == "__main__":
    main()