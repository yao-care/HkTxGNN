---
layout: default
title: Sotalol Hydrochloride
parent: 僅模型預測 (L5)
nav_order: 984
evidence_level: L5
indication_count: 6
drugbank_id: DB00489
monitor_inn: "Sotalol"
predicted_indications: ["sick sinus syndrome 2, autosomal dominant", "Wildervanck syndrome", "sarcoglycanopathy", "stroke disorder", "manic bipolar affective disorder", "macrocephaly, dysmorphic facies, and psychomotor retardation"]
last_modified_at: 2026-12-22
description: "Sotalol Hydrochloride：預測新適應症為Sick sinus syndrome 2, autosomal dominant（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Sotalol Hydrochloride
{: .fs-9 }

證據等級: **L5** | 預測適應症: **6** 個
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

## Sotalol Hydrochloride: Sick sinus syndrome 2, autosomal dominant
{: .text-alpha }

## 一句話總結

Sotalol Hydrochloride 是具 β 受體阻斷作用的第 III 類抗心律不整藥。
TxGNN 模型預測它可能對**家族性竇房結症候群第 2 型，體染色體顯性 (sick sinus syndrome 2, autosomal dominant)** 有效，但目前**沒有任何臨床試驗或文獻**支持，僅有模型預測，且機轉上反而可能加重心搏過緩。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Sick sinus syndrome 2, autosomal dominant |
| TxGNN 預測分數 | 0.9976 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Sotalol Hydrochloride 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Sotalol 兼具 β-腎上腺素受體阻斷（Vaughan Williams 第 II 類）及心臟動作電位時程延長（Vaughan Williams 第 III 類）之抗心律不整特性。Sotalol 的兩種異構物具有相似的第 III 類抗心律不整作用，而幾乎所有 β 阻斷活性均來自 l-異構物。」英文原文："Sotalol has both beta-adrenoreceptor blocking (Vaughan Williams Class II) and cardiac action potential duration prolongation (Vaughan Williams Class III) antiarrhythmic properties. The two isomers of sotalol have similar Class III antiarrhythmic effects, while the l-isomer is responsible for virtually all of the beta-blocking activity."（[DailyMed: Betapace (sotalol hydrochloride) prescribing information, Legacy Pharma USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a6a7702f-36c9-45db-b640-453dc324baee)，版本日期 2024-12-16；查閱日期 2026-12-22）。根據已知的藥理分類，Sotalol 是第 III 類抗心律不整藥，同時具有 β 受體阻斷活性，會減慢竇房結頻率與房室傳導。

這正是此預測需要謹慎看待的原因。竇房結症候群（例如 HCN4 相關型）本身即以竇房結功能障礙與心搏過緩為特徵，Sotalol 的藥理作用可能使其惡化。因此機轉上的關聯較可能是「有害」而非「治療」。

高模型分數不等於有療效。在缺乏任何試驗、文獻或機轉研究的情況下，這項預測只能視為待驗證的假說，且需優先排除安全性疑慮。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-42292 | APO-SOTALOL TAB 80MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-55173 | APT-SOTALOL TAB 80MG | 單一成分 | APT PHARMA LIMITED | 有效 |

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

另需特別留意：依本報告彙整的機轉分析，Sotalol 的 β 阻斷與延長心臟復極作用可能加重竇房結功能障礙與心搏過緩，若用於竇房結症候群患者，風險可能高於潛在效益。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測僅來自模型，沒有臨床試驗、文獻或機轉研究支持，證據等級為 L5。
- 藥理作用（減慢竇房結頻率與房室傳導）與疾病病理方向相反，可能造成傷害。

**若要推進需要：**
- 取得香港衛生署核准仿單，確認警語與禁忌症（特別是竇房結功能不全、心搏過緩相關內容）
- 補充詳細作用機轉資料（如查詢 DrugBank）
- 以機轉與文獻回顧評估 Sotalol 在 HCN4 相關竇房結功能障礙中的作用方向
- 在確認機轉上具合理性之前，不建議啟動臨床研究

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Betapace (sotalol hydrochloride) prescribing information, Legacy Pharma USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a6a7702f-36c9-45db-b640-453dc324baee) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Betapace (sotalol hydrochloride) prescribing information, Legacy Pharma USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a6a7702f-36c9-45db-b640-453dc324baee) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

