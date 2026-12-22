---
layout: default
title: Verapamil Hydrochloride
parent: 僅模型預測 (L5)
nav_order: 1101
evidence_level: L5
indication_count: 6
drugbank_id: DB00661
monitor_inn: "Verapamil"
predicted_indications: ["obsolete bundle branch block", "malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome", "periodic paralysis with transient compartment-like syndrome"]
last_modified_at: 2026-12-22
description: "Verapamil Hydrochloride：預測新適應症為束支阻滯 (obsolete bundle branch block)（證據等級 L5）。香港藥劑製品註冊：8 張（有效 7 張）"
---

# Verapamil Hydrochloride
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

## Verapamil Hydrochloride: 束支阻滯 (obsolete bundle branch block)
{: .text-alpha }

## 一句話總結

Verapamil Hydrochloride 是一種 L 型鈣離子通道阻斷劑，會減慢房室結傳導。
TxGNN 模型預測它可能對**束支阻滯 (obsolete bundle branch block)** 有效，
但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 束支阻滯 (obsolete bundle branch block) |
| TxGNN 預測分數 | 0.9962 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 7 張／共 8 張） |
| 許可證數 | 8 張（有效 7 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Verapamil Hydrochloride 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「原發性高血壓：Verapamil透過降低全身血管阻力而發揮降血壓作用，通常不會引致直立性血壓下降或反射性心動過速；心動過緩（心率低於50次/分鐘）並不常見（1.4%）。在等長或動態運動期間，verapamil hydrochloride不會改變心室功能正常患者的心臟收縮功能。」英文原文："Essential hypertension: Verapamil exerts antihypertensive effects by decreasing systemic vascular resistance, usually without orthostatic decreases in blood pressure or reflex tachycardia; bradycardia (rate less than 50 beats/min) is uncommon (1.4%). During isometric or dynamic exercise, verapamil hydrochloride does not alter systolic cardiac function in patients with normal ventricular function."（[DailyMed: verapamil hydrochloride prescribing information, Preferred Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=af1249b0-e889-4f02-bdc2-54862de0545e)，版本日期 2026-10-30；查閱日期 2026-12-22）。就已知藥理而言，Verapamil 是 L 型鈣離子通道阻斷劑，會減慢房室結傳導，臨床上用於上心室性心律不整等情況。

然而，這個機轉與束支阻滯之間的關聯並不直觀。在傳導系統疾病的病人中，Verapamil 通常需要避免或謹慎使用，因為它可能使傳導阻滯惡化。因此，從機轉上看，這個預測的治療合理性存疑。

此外，「束支阻滯」在資料中被標示為已淘汰（obsolete）的疾病名稱，高分可能反映的是疾病本體論（ontology）的人為產物，或僅是與傳導疾病之間的關聯，而非真正的治療效果。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-01261 | ISOPTIN TAB 40 MG | 單一成分 | ABBOTT LAB LTD | 有效 |
| HK-26481 | ISOPTIN SR TAB 240MG SUSTAINED-RELEASE | 單一成分 | ABBOTT LAB LTD | 有效 |
| HK-33699 | ANPEC 40 TAB 40MG | 單一成分 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |
| HK-33700 | ANPEC 80 TAB 80MG | 單一成分 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |
| HK-36259 | APO-VERAP TAB 80MG | 單一成分 | HIND WING CO LTD | 有效 |

上表列出其中 5 張（共 8 張）。

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數很高（0.9962），但沒有任何臨床試驗或文獻支持，證據等級為 L5。

**若要推進需要：**
- 確認該疾病名稱在現行分類中對應的實際疾病，釐清預測是否有臨床意義
- 取得 Verapamil 詳細的作用機轉資料
- 取得香港仿單的警語與禁忌症，特別是對傳導系統疾病的限制
- 在傳導障礙族群中進行文獻回顧與安全性評估，之後才考慮任何臨床研究

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: verapamil hydrochloride prescribing information, Preferred Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=af1249b0-e889-4f02-bdc2-54862de0545e) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

