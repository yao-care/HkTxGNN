---
layout: default
title: Denosumab
parent: 僅模型預測 (L5)
nav_order: 256
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "DENOSUMAB"
predicted_indications: ["severe nonproliferative diabetic retinopathy", "diabetic retinopathy"]
description: "Denosumab：預測新適應症為嚴重非增殖性糖尿病視網膜病變 (severe nonproliferative diabetic retinopathy)（證據等級 L5）。香港藥劑製品註冊：4 張（有效 4 張）"
---

# Denosumab
{: .fs-9 }

證據等級: **L5** | 預測適應症: **2** 個
{: .fs-6 .fw-300 }

---

## 目錄
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## 藥師評估報告

</div>

## Denosumab: 嚴重非增殖性糖尿病視網膜病變 (severe nonproliferative diabetic retinopathy)
{: .text-alpha }

## 一句話總結

Denosumab 是一種 RANKL 抑制劑，原本用於骨質疏鬆症（含停經後骨質疏鬆與藥物引起的骨質疏鬆）。
TxGNN 模型預測它可能對**嚴重非增殖性糖尿病視網膜病變 (Severe Nonproliferative Diabetic Retinopathy)** 有效，
但目前**沒有臨床試驗**，也**沒有直接相關文獻**，僅屬模型預測。

> 說明：模型另預測「糖尿病視網膜病變 (Diabetic Retinopathy)」（分數 0.9923），有 2 篇間接文獻。以下主要以排名第一的預測適應症為準，並於相關段落補充第二項預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 嚴重非增殖性糖尿病視網膜病變 (severe nonproliferative diabetic retinopathy) |
| TxGNN 預測分數 | 0.9963 |
| 證據等級 | L5（僅有模型預測） |
| 香港上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效 4 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Denosumab 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Denosumab 產品與 RANKL 結合；RANKL 是一種跨膜或可溶性蛋白質，對蝕骨細胞（負責骨吸收的細胞）的形成、功能及存活至關重要。Denosumab 產品可阻止 RANKL 活化其位於蝕骨細胞及其前驅細胞表面的受體 RANK。」英文原文："Denosumab products bind to RANKL, a transmembrane or soluble protein essential for the formation, function, and survival of osteoclasts, the cells responsible for bone resorption. Denosumab products prevent RANKL from activating its receptor, RANK, on the surface of osteoclasts and their precursors."（[DailyMed: Conexxence (denosumab) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39a0a789-778f-4695-b3a9-61643e6396cd)，版本日期 2026-11-04；查閱日期 2026-11-19）。已知 Denosumab 是針對 RANKL 的單株抗體，可抑制 RANK/RANKL 訊號，減少破骨細胞活化，進而降低骨流失。

RANK/RANKL 訊號也曾被報告與發炎及血管病變有關，理論上可能與視網膜微血管疾病有關聯。不過這只是**合理但尚未驗證的推測**，無法由目前資料證實。

第二項預測（糖尿病視網膜病變）有兩篇間接文獻。其中一篇 2024 年的真實世界世代研究與統合分析顯示，Denosumab 相較於雙磷酸鹽類，與較低的第 2 型糖尿病發生率、足部潰瘍風險及全因死亡率相關。該研究並未直接回答視網膜病變的療效。另一篇是糖尿病族群的 FRAX 骨折風險評估，與 Denosumab 對視網膜的作用無關。

## 臨床試驗證據

目前無相關臨床試驗登記

## 文獻證據

針對排名第一的預測（嚴重非增殖性糖尿病視網膜病變）：目前無相關文獻。

針對第二項預測（糖尿病視網膜病變），僅有以下間接文獻：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [38899553](https://pubmed.ncbi.nlm.nih.gov/38899553/) | 2024 | 世代研究／統合分析（依標題推斷，未經確認） | Diabetes, Obesity & Metabolism | Denosumab 相較雙磷酸鹽類，與較低的第 2 型糖尿病發生率、足部潰瘍風險及全因死亡率相關；未直接評估視網膜病變療效 |
| [36960265](https://pubmed.ncbi.nlm.nih.gov/36960265/) | 2023 | 觀察性／臨床工具評估（依標題推斷，未經確認） | Cureus | 評估第 2 型糖尿病成人使用 FRAX 工具的骨折風險；與 Denosumab 視網膜療效無直接關係 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68757 | WYOST SOLUTION FOR INJECTION 120MG/1.7ML | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-68756 | JUBBONTI SOLUTION FOR INJECTION IN PRE-FILLED SYRINGE 60MG/1ML | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-61163 | XGEVA SOLUTION FOR INJECTION 120MG | 單一成分 | AMGEN HONG KONG LIMITED | 有效 |
| HK-60588 | PROLIA SOLUTION FOR INJECTION IN PRE-FILLED SYRINGE 60MG/ML (USA) | 單一成分 | AMGEN HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

## 安全性考量

- **藥物交互作用**：已查得 100 筆交互作用紀錄，以下為部分中度（Moderate）等級項目：
  - 皮質類固醇：Hydrocortisone、Triamcinolone、Dexamethasone、Betamethasone、Budesonide、Prednisolone、Prednisone、Methylprednisolone
  - 免疫調節或抑制相關藥物：Tacrolimus、Mercaptopurine、Dupilumab、Levamisole
  - 放射性或放射免疫藥物：Ibritumomab tiuxetan、Tositumomab、Iobenguane (I-131)

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 排名第一的預測目前僅有模型分數（0.9963），沒有臨床試驗和直接文獻，屬於 L5。第二項預測也只有間接文獻（L4），無法支持視網膜病變療效。
- 作用機轉資料缺漏，機轉連結無法驗證。

**若要推進需要：**
- 補齊 Denosumab 的作用機轉資料，並評估 RANK/RANKL 與視網膜微血管病變的機轉關聯
- 進行前臨床研究（如糖尿病視網膜病變動物模型）或回溯性世代研究，直接評估視網膜病變結局
- 取得香港衛生署核准仿單，確認警語、禁忌症與核准適應症
- 評估給藥途徑的可行性（目前為全身性注射劑，是否適合眼科用途尚待確認）

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Conexxence (denosumab) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39a0a789-778f-4695-b3a9-61643e6396cd) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

