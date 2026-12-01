---
layout: default
title: Verteporfin
parent: 僅模型預測 (L5)
nav_order: 933
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "VERTEPORFIN"
predicted_indications: ["mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies"]
description: "Verteporfin：預測新適應症為核 DNA 異常所致的粒線體氧化磷酸化異常疾病 (mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Verteporfin
{: .fs-9 }

證據等級: **L5** | 預測適應症: **1** 個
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

## Verteporfin: 核 DNA 異常所致的粒線體氧化磷酸化異常疾病 (mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies)
{: .text-alpha }

## 一句話總結

Verteporfin 是一種光敏劑，原本搭配光照（光動力療法）用於治療黃斑部病變。
TxGNN 模型預測它可能對**核 DNA 異常所致的粒線體氧化磷酸化異常疾病 (mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies)** 有效，
但目前**沒有臨床試驗與文獻**支持，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 核 DNA 異常所致的粒線體氧化磷酸化異常疾病 (mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies) |
| TxGNN 預測分數 | 0.9949 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Verteporfin 作用機轉（非官方翻譯）：「DNA 抑制劑」。英文原文："DNA inhibitor"（[ChEMBL CHEMBL5314346 (verteporfin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL5314346)，CC BY-SA 3.0；查閱日期 2026-11-19）。已知 Verteporfin 是苯并卟啉（benzoporphyrin）類光敏劑，經光照活化後產生活性氧（ROS），用於新生血管性黃斑部病變的光動力療法。

前臨床研究另有報告指出，它可能在不依賴光照的情況下抑制 Hippo 路徑中的 YAP-TEAD 交互作用。與粒線體疾病之間可能的連結，推測涉及粒線體功能、氧化壓力或細胞壓力訊號的改變，但這些都尚未被驗證。

需要特別注意的是，Verteporfin 光活化時產生活性氧，對於本身已有氧化磷酸化功能障礙的疾病，理論上可能有害。此預測目前僅能視為提出假說，並無實際研究支持。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-48053 | VISUDYNE POWDER FOR INJECTION 15MG | 單一成分 | ZUELLIG PHARMA LIMITED | 有效 |

<!-- licenses:end -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自藥物與疾病關聯資料，非仿單原文）：遺傳性卟啉症、卟啉代謝疾病、卟啉症、肝臟疾病、膽囊疾病。
- **藥物交互作用**：共查得 100 筆，以下為已列出的主要項目，多數為中度：
  - 四環素類抗生素：Doxycycline、Tetracycline、Minocycline（含外用劑型）
  - 磺醯脲類降血糖藥：Chlorpropamide、Glimepiride、Glipizide、Glyburide、Tolazamide、Acetohexamide、Tolbutamide
  - 其他：Acetylsalicylic acid、Levofloxacin、Mannitol、Sulfasalazine、Beta carotene、Papaverine
  - Polymyxin B 為輕度交互作用
- 這些交互作用多與光敏感性相關的風險有關。

仿單的警語與禁忌症資料尚未取得，詳細安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測僅來自模型的高分（0.9949），沒有任何臨床試驗或文獻佐證，證據等級為 L5。
- 光敏劑經光照產生活性氧的特性，對於本身已有氧化磷酸化功能障礙的疾病可能有害，且機轉資料缺漏，無法驗證其合理性。

**若要推進需要：**
- 取得 Verteporfin 的作用機轉資料，釐清與粒線體疾病的機轉連結
- 進行文獻回顧與前臨床研究（細胞或動物模型），評估在粒線體功能異常下的效果與氧化壓力風險
- 取得香港衛生署核准仿單，完成警語與禁忌症的安全性評估
- 確認給藥途徑與光照需求是否適用於預測的新適應症

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL5314346 (verteporfin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL5314346) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

