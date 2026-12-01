---
layout: default
title: Axitinib
parent: 僅模型預測 (L5)
nav_order: 89
evidence_level: L5
indication_count: 4
monitor_inn: "Axitinib"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "angiolipoma", "familial spontaneous pneumothorax"]
last_modified_at: 2026-11-24
description: "Axitinib：預測新適應症為脂肪肉瘤 (liposarcoma)（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Axitinib
{: .fs-9 }

證據等級: **L5** | 預測適應症: **4** 個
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

## Axitinib：血管新生抑制劑（VEGFR 酪胺酸激酶抑制劑）→ 脂肪肉瘤 (liposarcoma)
{: .text-alpha }

## 一句話總結

Axitinib 是一種口服酪胺酸激酶抑制劑，在香港已有上市許可證。
TxGNN 模型預測它可能對**脂肪肉瘤 (liposarcoma)** 有效，
目前**沒有臨床試驗**，僅有 **1 篇前臨床文獻**支持這個方向。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 脂肪肉瘤 (liposarcoma) |
| TxGNN 預測分數 | 0.9987 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Axitinib 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Axitinib已證實在治療血漿濃度下可抑制受體酪胺酸激酶，包括血管內皮生長因子受體（VEGFR）-1、VEGFR-2及VEGFR-3。此等受體與病理性血管新生、腫瘤生長及癌症進展有關。」英文原文："Axitinib has been shown to inhibit receptor tyrosine kinases including vascular endothelial growth factor receptors (VEGFR)-1, VEGFR-2, and VEGFR-3 at therapeutic plasma concentrations. These receptors are implicated in pathologic angiogenesis, tumor growth, and cancer progression."（[DailyMed: Inlyta (axitinib) prescribing information, U.S. Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8a903e31-936e-4ed7-8a59-59f32374f338)，版本日期 2026-03-12；查閱日期 2026-11-19）。根據已知資訊，Axitinib 屬於抗血管新生的標靶藥物類別，一般認為其作用與抑制 VEGFR/PDGFR 訊號有關。

一篇 2016 年的前臨床研究在黏液樣脂肪肉瘤（myxoid liposarcoma）細胞模型中發現，Axitinib 具有抗血管新生與抗腫瘤活性，與血管新生抑制的機轉方向一致。

不過，該研究的對象是細胞株與動物模型，並非臨床試驗，而且只涵蓋黏液樣亞型。目前沒有任何研究直接在脂肪肉瘤患者身上測試 Axitinib，因此證據等級依規則定為 L5。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [27822137](https://pubmed.ncbi.nlm.nih.gov/27822137/) | 2016 | 前臨床研究 | Sarcoma | 在黏液樣脂肪肉瘤細胞模型中，Axitinib 展現抗血管新生與抗腫瘤活性 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-62088 | INLYTA TAB 1MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-62089 | INLYTA TAB 5MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（酪胺酸激酶抑制劑） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單的警語與注意事項 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

## 安全性考量

- **藥物交互作用**：已查詢到 100 筆交互作用紀錄，以下列出較重要者：
  - **嚴重 (Major)**：Clarithromycin、Dexamethasone
  - **中度 (Moderate)**：Aprepitant、Clotrimazole、Miconazole、Naltrexone
  - **輕微 (Minor)**：多種制酸劑與胃酸抑制劑，如 Famotidine、Ranitidine、Rabeprazole、Esomeprazole、Lansoprazole、Cimetidine、氫氧化鋁、碳酸鈣、氫氧化鎂等

其他警語與禁忌症資料，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前沒有任何臨床試驗，僅有一篇聚焦於黏液樣脂肪肉瘤的前臨床研究，尚無直接的臨床證據，證據等級為 L5。
- 作用機轉與安全性資料（仿單警語、禁忌症）均不完整，現階段不宜推進。

**若要推進需要：**
- 取得 Axitinib 的作用機轉資料，並分析與脂肪肉瘤各亞型的機轉關聯
- 取得香港仿單的警語與禁忌症
- 進行更多前臨床驗證（涵蓋不同脂肪肉瘤亞型），並設計小型臨床試驗（如 Phase 2）
- 評估與強效 CYP3A4 影響藥物（如 Clarithromycin）及 Dexamethasone 併用時的風險管理

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Inlyta (axitinib) prescribing information, U.S. Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8a903e31-936e-4ed7-8a59-59f32374f338) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

