---
layout: default
title: Amiloride Hydrochloride
parent: 僅模型預測 (L5)
nav_order: 56
evidence_level: L5
indication_count: 5
drugbank_id: DB00594
monitor_inn: "Amiloride"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome", "chronic pulmonary heart disease"]
last_modified_at: 2026-12-22
description: "Amiloride Hydrochloride：預測新適應症為惡性高血壓性腎病 (malignant hypertensive renal disease)（證據等級 L5）。香港藥劑製品註冊：5 張（有效 5 張）"
---

# Amiloride Hydrochloride
{: .fs-9 }

證據等級: **L5** | 預測適應症: **5** 個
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

## Amiloride Hydrochloride: 惡性高血壓性腎病 (malignant hypertensive renal disease)
{: .text-alpha }

## 一句話總結

Amiloride Hydrochloride 是一種保鉀利尿劑，作用於上皮鈉通道。
TxGNN 模型預測它可能對**惡性高血壓性腎病 (malignant hypertensive renal disease)** 有效，
但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 惡性高血壓性腎病 (malignant hypertensive renal disease) |
| TxGNN 預測分數 | 0.9982 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 5 張／共 5 張） |
| 許可證數 | 5 張（有效 5 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Amiloride Hydrochloride 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Amiloride HCl為一種保鉀（抗排鉀）藥物，具有弱效（與thiazide類利尿劑相比）的排鈉、利尿及降血壓活性。在部分臨床研究中，這些作用與thiazide類利尿劑的作用具有部分加成效果。」英文原文："Amiloride HCl is a potassium-conserving (antikaliuretic) drug that possesses weak (compared with thiazide diuretics) natriuretic, diuretic, and antihypertensive activity. These effects have been partially additive to the effects of thiazide diuretics in some clinical studies."（[DailyMed: amiloride hydrochloride prescribing information, Kesin Pharma Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5eedadbd-9be9-b920-e063-6394a90afa68)，版本日期 2026-11-11；查閱日期 2026-12-22）。根據已知的藥理知識，amiloride 會阻斷遠端腎元的上皮鈉通道 (ENaC)，減少鈉的再吸收與鉀的排出，理論上可能降低血壓與容量負荷。

不過，這個推論相當薄弱。惡性高血壓是需要快速、可調整劑量降壓的急症，而保鉀利尿劑作用緩慢，不太適合作為主要治療。此外，目前沒有任何針對惡性高血壓性腎病的試驗或文獻。0.9982 的分數只是計算預測，不等於臨床療效。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-25543 | AMILORIDE TAB 5MG | 單一成分 | JEAN-MARIE PHARMACAL CO LTD | 有效 |

上表列出其中 1 張（共 5 張）。

<!-- licenses:end -->

其餘 4 張許可證為含 amiloride 的複方產品，無法用來說明單一成分的核准或上市情形，故不列出。

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測僅來自模型，沒有臨床試驗或文獻佐證，證據等級為 L5。
- 以機轉與臨床情境來看，緩效的保鉀利尿劑不太適合惡性高血壓這類急症。

**若要推進需要：**
- 取得 amiloride 詳細的作用機轉資料
- 取得香港仿單的警語與禁忌症資料，進行安全性初篩
- 系統性搜尋惡性高血壓性腎病相關的臨床與前臨床研究
- 評估 amiloride 起效速度與該病所需急性降壓的相容性，以及高血鉀與腎功能惡化的風險

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: amiloride hydrochloride prescribing information, Kesin Pharma Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5eedadbd-9be9-b920-e063-6394a90afa68) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: amiloride hydrochloride prescribing information, Kesin Pharma Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5eedadbd-9be9-b920-e063-6394a90afa68) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

