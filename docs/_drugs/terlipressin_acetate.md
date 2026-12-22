---
layout: default
title: Terlipressin Acetate
parent: 僅模型預測 (L5)
nav_order: 1025
evidence_level: L5
indication_count: 7
drugbank_id: DB02638
monitor_inn: "Terlipressin"
predicted_indications: ["open-angle glaucoma", "primary hereditary glaucoma", "pulmonary hypertension", "kyphoscoliotic heart disease", "esotropia", "glaucoma 1, open angle", "headache disorder"]
last_modified_at: 2026-12-22
description: "Terlipressin Acetate：預測新適應症為開角型青光眼 (open-angle glaucoma)（證據等級 L5）。香港藥劑製品註冊：6 張（有效 6 張）"
---

# Terlipressin Acetate
{: .fs-9 }

證據等級: **L5** | 預測適應症: **7** 個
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

## Terlipressin Acetate: 開角型青光眼 (open-angle glaucoma)
{: .text-alpha }

## 一句話總結

Terlipressin Acetate 是血管加壓素（lysine-vasopressin）的前驅藥物，偏好作用於 V1 受體，主要透過內臟與全身血管收縮發揮作用。
TxGNN 模型預測它可能對**開角型青光眼 (open-angle glaucoma)** 有效，但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 開角型青光眼 (open-angle glaucoma) |
| TxGNN 預測分數 | 0.9978 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 6 張／共 6 張） |
| 許可證數 | 6 張（有效 6 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Terlipressin Acetate 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Terlipressin 是一種合成血管加壓素類似物，對血管加壓素 V 1 受體的選擇性為 V 2 受體的兩倍。Terlipressin 既可作為離胺酸血管加壓素（lysine-vasopressin）的前驅藥，本身亦具有藥理活性。」英文原文："Terlipressin is a synthetic vasopressin analogue with twice the selectivity for vasopressin V 1 receptors versus V 2 receptors. Terlipressin acts as both a prodrug for lysine-vasopressin, as well as having pharmacologic activity on its own."（[DailyMed: Terlivaz (terlipressin) prescribing information, Keenova Hospital Products Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3a35b86c-f451-4fac-8499-43019e4da354)，版本日期 2026-10-23；查閱日期 2026-12-22）。根據已知資訊，Terlipressin 是血管加壓素 V1 受體偏好型促效劑，也是 lysine-vasopressin 的前驅藥物，主要作用是內臟與全身血管收縮。

就現有資料而言，找不到從這類作用通往降低眼壓或保護視神經的既定途徑。反過來說，全身性血管收縮在理論上還可能使眼部灌流變差，對青光眼不利。

0.9978 的 TxGNN 分數僅代表模型預測，沒有任何試驗或文獻支持，因此不應視為療效證據。同一份預測清單中，青光眼相關項目（原發性遺傳性青光眼、「glaucoma 1, open angle」）多為近似或重複的本體條目，彼此並不構成獨立的支持。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-36916 | GLYPRESSIN 1MG/VIAL INJ WITH SOLVENT | 單一成分 | FERRING PHARMACEUTICALS LTD | 有效 |
| HK-61791 | GLYPRESSIN SOLUTION FOR INJECTION 1MG/8.5ML | 單一成分 | FERRING PHARMACEUTICALS LTD | 有效 |
| HK-66714 | TERLIPRESSIN ACETATE EVER PHARMA SOLUTION FOR INJECTION 1MG/5ML | 單一成分 | EVER NEURO PHARMA (ASIA) LIMITED | 有效 |
| HK-66715 | TERLIPRESSIN ACETATE EVER PHARMA SOLUTION FOR INJECTION 2MG/10ML | 單一成分 | EVER NEURO PHARMA (ASIA) LIMITED | 有效 |
| HK-68775 | TERLIPRESSIN AFT SOLUTION FOR INJECTION 1MG/8.5ML | 單一成分 | UNITED ITALIAN CORP (HK) LTD | 有效 |

上表列出其中 5 張（共 6 張）。

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

另外值得留意：全身性血管收縮可能影響眼部灌流，這只是理論上的疑慮，目前沒有資料可以驗證。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗或文獻直接研究 Terlipressin 用於開角型青光眼，證據等級僅為 L5。
- 機轉上也缺乏合理的連結，且血管收縮作用可能對眼部灌流不利。

**若要推進需要：**
- 取得詳細的作用機轉資料，並釐清 V1 受體與眼壓調節或視神經保護之間是否真有關聯。
- 進行前臨床研究（如眼壓、視網膜灌流的動物或離體模型），並評估給藥途徑是否可行（目前僅有注射劑型）。
- 取得仿單的警語與禁忌資料，完成安全性篩選。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Terlivaz (terlipressin) prescribing information, Keenova Hospital Products Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3a35b86c-f451-4fac-8499-43019e4da354) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Terlivaz (terlipressin) prescribing information, Keenova Hospital Products Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3a35b86c-f451-4fac-8499-43019e4da354) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

