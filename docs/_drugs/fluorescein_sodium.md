---
layout: default
title: Fluorescein Sodium
parent: 僅模型預測 (L5)
nav_order: 461
evidence_level: L5
indication_count: 10
drugbank_id: DB00693
monitor_inn: "Fluorescein"
predicted_indications: ["Prinzmetal angina", "antithrombin deficiency type 2", "rheumatoid arthritis", "factor 5 excess with spontaneous thrombosis", "hemoglobinopathy", "heparin cofactor 2 deficiency", "thrombophilia", "hyperthyroidism", "partial deletion of the short arm of chromosome 16", "beta-thalassemia with other manifestations"]
last_modified_at: 2026-12-22
description: "Fluorescein Sodium：預測新適應症為變異型心絞痛 (Prinzmetal angina)（證據等級 L5）。香港藥劑製品註冊：3 張（有效 3 張）"
---

# Fluorescein Sodium
{: .fs-9 }

證據等級: **L5** | 預測適應症: **10** 個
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

## Fluorescein Sodium: 變異型心絞痛 (Prinzmetal angina)
{: .text-alpha }

## 一句話總結

Fluorescein Sodium（螢光素鈉）是一種診斷用螢光染劑，主要用於眼科血管攝影與眼表染色。
TxGNN 模型預測它可能對**變異型心絞痛 (Prinzmetal angina)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 變異型心絞痛 (Prinzmetal angina) |
| TxGNN 預測分數 | 0.9981 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Fluorescein Sodium 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Fluorescein sodium 對波長介於 465 至 490 nm 之間的電磁輻射及光產生反應並發出螢光，即發出波長為 520 至 530 nm 的光。因此，該碳氫化合物受藍光激發，並發出呈黃綠色的光。」英文原文："Fluorescein sodium responds to electromagnetic radiation and light between the wavelengths of 465 to 490 nm and fluoresces, i.e., emits light at wavelengths of 520 to 530 nm. Thus, the hydrocarbon is excited by blue light and emits light that appears yellowish green."（[DailyMed: Ak-Fluor (fluorescein) prescribing information, Long Grove Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=73511e79-c050-4dc0-aa2f-a79ed320b5b0)，版本日期 2026-02-26；查閱日期 2026-12-22）。Fluorescein 是診斷用螢光染劑，用於血管攝影與眼表染色，並非治療性藥物。

就現有資訊判斷，它沒有已知的血管擴張作用，也不具調節冠狀動脈痙攣的活性，
與變異型心絞痛（冠狀動脈痙攣所致）之間找不到合理的機轉關聯。

0.9981 的分數來自網路型模型的關聯推論，並沒有臨床或文獻證據佐證。因此這個預測目前只能視為假說，不宜視為有根據的再利用方向。

## 臨床試驗證據

目前無相關臨床試驗登記

## 文獻證據

目前無相關文獻

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-08618 | FLUORETS OPHTHALMIC STRIPS 1MG | 單一成分 | BAUSCH & LOMB (HK) LTD | 有效 |
| HK-49096 | FLUO STRIPS 1MG | 單一成分 | E&E OPTICS O/B DREIMLENS OPTICS LIMITED | 有效 |
| HK-59383 | FLUORESCITE INJ 10% | 單一成分 | ALCON HONG KONG LTD | 有效 |

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測僅有模型分數，沒有任何臨床試驗或文獻直接研究變異型心絞痛，證據等級為 L5。
- Fluorescein 是診斷染劑，缺乏血管擴張或抗痙攣的機轉依據，不建議推進。

**若要推進需要：**
- 取得 Fluorescein 的作用機轉資料，並確認是否存在冠狀動脈血管反應相關的藥理作用
- 進行前臨床研究（如離體冠狀動脈血管反應實驗），驗證是否有任何抗痙攣活性
- 取得香港原廠仿單的警語與禁忌資料，完成基本安全性評估
- 評估靜脈注射診斷劑的給藥特性是否適合長期治療用途

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Ak-Fluor (fluorescein) prescribing information, Long Grove Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=73511e79-c050-4dc0-aa2f-a79ed320b5b0) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Ak-Fluor (fluorescein) prescribing information, Long Grove Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=73511e79-c050-4dc0-aa2f-a79ed320b5b0) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

