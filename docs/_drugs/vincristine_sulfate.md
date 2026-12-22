---
layout: default
title: Vincristine Sulfate
parent: 僅模型預測 (L5)
nav_order: 1110
evidence_level: L5
indication_count: 2
drugbank_id: DB00541
monitor_inn: "Vincristine"
predicted_indications: ["vertebral anomalies and variable endocrine and T-cell dysfunction", "retroperitoneal neoplasm"]
last_modified_at: 2026-12-22
description: "Vincristine Sulfate：預測新適應症為脊椎異常合併多變性內分泌及 T 細胞功能障礙 (vertebral anomalies and variable endocrine and T-cell dysfunction)（證據等級 L5）。香港藥劑製品註冊：3 張（有效 3 張）"
---

# Vincristine Sulfate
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

## Vincristine Sulfate: 脊椎異常合併多變性內分泌及 T 細胞功能障礙 (vertebral anomalies and variable endocrine and T-cell dysfunction)
{: .text-alpha }

## 一句話總結

Vincristine Sulfate 是一種作用於微管的細胞毒性抗腫瘤藥物。
TxGNN 模型預測它可能對**脊椎異常合併多變性內分泌及 T 細胞功能障礙 (vertebral anomalies and variable endocrine and T-cell dysfunction)** 有效，但目前**沒有任何臨床試驗或文獻**支持這個預測，僅有模型分數。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 脊椎異常合併多變性內分泌及 T 細胞功能障礙 (vertebral anomalies and variable endocrine and T-cell dysfunction) |
| TxGNN 預測分數 | 0.9924 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Vincristine Sulfate 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Vincristine sulfate 的作用機轉仍在研究中。Vincristine sulfate 的作用機轉與抑制有絲分裂紡錘體中微管的形成有關，導致分裂中的細胞停滯於中期。」英文原文："The mechanisms of action of vincristine sulfate remain under investigation. The mechanism of action of vincristine sulfate has been related to the inhibition of microtubule formation in mitotic spindle, resulting in an arrest of dividing cells at the metaphase stage."（[DailyMed: vincristine sulfate prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b22e4c8e-dbe1-4d4b-a026-e1812974071c)，版本日期 2026-02-17；查閱日期 2026-12-22）。一般認為 vincristine 屬於長春花生物鹼類，透過抑制微管聚合、使細胞分裂停滯於中期，主要作用於快速增殖的腫瘤細胞。

此預測的疾病是一種罕見的先天性症候群，特徵為脊椎異常，並伴有不同程度的內分泌與 T 細胞功能異常。這類疾病的病理與細胞快速增殖無明確關聯，因此從抗有絲分裂的機轉來看，並沒有明顯的合理連結。

本次整理的資料中，支持此預測的只有模型的高分數，沒有臨床試驗、文獻或機轉研究佐證。此預測目前只能視為假說，不宜解讀為有療效依據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-50937 | VINRACINE INJ 1MG/ML | 單一成分 | HEALTHCARE PHARMASCIENCE LIMITED | 有效 |
| HK-58669 | VINCRISTINE SULFATE FOR INJ 1MG | 單一成分 | MAIN LIFE CORP LTD | 有效 |
| HK-59252 | VINCRISTINE SULPHATE PHARMACHEMIE INJ 1MG/ML | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |

<!-- licenses:end -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（長春花生物鹼類，微管抑制劑） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單的警語與注意事項 |
| 處置防護 | 需依細胞毒性藥物處置規範操作 |

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
此預測僅有 TxGNN 分數 0.9924 作為依據，沒有臨床試驗、文獻或機轉資料支持，證據等級為 L5。藥物的抗有絲分裂機轉與預測疾病的病理之間也看不出明確關聯，且此藥為細胞毒性化療藥物，毒性風險不低，目前不建議推進。

**若要推進需要：**
- 取得完整的作用機轉資料，並釐清其與此罕見症候群病理之間是否存在合理連結
- 進行系統性文獻檢索，確認是否有任何直接研究此疾病的報告
- 取得香港原廠仿單，完成警語、禁忌與藥物交互作用的安全性評估
- 評估此罕見疾病的病人族群是否能承受細胞毒性藥物的風險

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: vincristine sulfate prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b22e4c8e-dbe1-4d4b-a026-e1812974071c) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: vincristine sulfate prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b22e4c8e-dbe1-4d4b-a026-e1812974071c) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

