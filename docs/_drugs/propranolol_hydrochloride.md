---
layout: default
title: Propranolol Hydrochloride
parent: 僅模型預測 (L5)
nav_order: 881
evidence_level: L5
indication_count: 4
drugbank_id: DB00571
monitor_inn: "Propranolol"
predicted_indications: ["distal myopathy, Tateyama type", "congenital myopathy with excess of thin filaments", "chondroma", "cirrhotic cardiomyopathy"]
last_modified_at: 2026-12-22
description: "Propranolol Hydrochloride：預測新適應症為舘山型遠端肌病變 (distal myopathy, Tateyama type)（證據等級 L5）。香港藥劑製品註冊：17 張（有效 17 張）"
---

# Propranolol Hydrochloride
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

## Propranolol Hydrochloride: 舘山型遠端肌病變 (distal myopathy, Tateyama type)
{: .text-alpha }

## 一句話總結

Propranolol Hydrochloride 是一種 β 腎上腺素受體拮抗劑，在香港已有多張單方製劑許可證。
TxGNN 模型預測它可能對**舘山型遠端肌病變 (distal myopathy, Tateyama type)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 舘山型遠端肌病變 (distal myopathy, Tateyama type) |
| TxGNN 預測分數 | 0.9940 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 17 張／共 17 張） |
| 許可證數 | 17 張（有效 17 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Propranolol Hydrochloride 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Propranolol抗高血壓作用的機制尚未確立。可能參與促成抗高血壓作用的因素包括：心輸出量減少、腎臟釋放腎素受抑制，以及來自腦部血管運動中樞的張力性交感神經傳出減少。」英文原文："The mechanism of the antihypertensive effect of propranolol has not been established. Among the factors that may be involved in contributing to the antihypertensive action include: decreased cardiac output, inhibition of renin release by the kidneys, and diminution of tonic sympathetic nerve outflow from vasomotor centers in the brain."（[DailyMed: Propranolol Hydrochloride Er (propranolol hydrochloride) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5415904b-90da-48e8-9f9e-f86749aa129c)，版本日期 2026-08-27；查閱日期 2026-12-22）。已知 Propranolol 屬於非選擇性 β 腎上腺素受體拮抗劑，但本報告所用資料並未提供其作用機轉的完整描述。

舘山型遠端肌病變是一種罕見的遠端肌病變，與 caveolin-3 相關路徑有關。就現有資料而言，β 腎上腺素阻斷與這種肌病變的病理機轉之間，看不出明確的關聯。

因此，0.9940 的分數僅代表模型的計算結果，無法由臨床或文獻資料佐證，任何機轉上的解釋目前都只是推測。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-12428 | SYNOLOL TAB 10MG | 單一成分 | JEAN-MARIE PHARMACAL CO LTD | 有效 |
| HK-16631 | PROPRANOLOL TAB 10MG | 單一成分 | KAI YUEN PHARMACEUTICAL CO | 有效 |
| HK-17844 | PROPRANOLOL TAB 10MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-30320 | PROPRANOLOL TAB 10MG | 單一成分 | CHRISTO PHARM LTD | 有效 |
| HK-33813 | DERALIN 10 TAB 10MG | 單一成分 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 17 張）。

<!-- licenses:end -->

目前共有 17 張單方製劑許可證，皆為有效狀態，此處僅列出 5 張主要許可證。

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前沒有任何臨床試驗或文獻直接研究此疾病，證據等級為 L5，僅有模型預測。
- 在現有資料中，β 受體阻斷與此罕見遠端肌病變之間缺乏可支持的機轉關聯，且作用機轉與安全性資料都有缺口。

**若要推進需要：**
- 補齊 Propranolol 的作用機轉資料（例如查詢 DrugBank）
- 取得香港仿單的警語與禁忌資料，完成安全性初步篩選
- 進行系統性文獻搜尋，確認舘山型遠端肌病變（含 caveolin-3 相關路徑）與 β 阻斷之間是否有任何前臨床或機轉證據
- 在有任何實證支持之前，不建議投入臨床開發資源

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Propranolol Hydrochloride Er (propranolol hydrochloride) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5415904b-90da-48e8-9f9e-f86749aa129c) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

