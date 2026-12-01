---
layout: default
title: Benralizumab
parent: 僅模型預測 (L5)
nav_order: 103
evidence_level: L5
indication_count: 5
monitor_inn: "BENRALIZUMAB"
predicted_indications: ["thrombocytopenia due to immune destruction", "dermatitis", "acne keloid", "neonatal dermatomyositis", "amyopathic dermatomyositis"]
last_modified_at: 2026-11-24
description: "Benralizumab：預測新適應症為免疫性血小板減少症 (thrombocytopenia due to immune destruction)（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Benralizumab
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

## Benralizumab：IL-5 受體 α 單株抗體（嗜酸性球清除）→ 免疫性血小板減少症 (thrombocytopenia due to immune destruction)
{: .text-alpha }

## 一句話總結

Benralizumab 是一種針對 IL-5 受體 α 亞單位（IL5RA）的單株抗體，可透過抗體依賴性細胞毒殺作用清除嗜酸性球與嗜鹼性球。
TxGNN 模型預測它可能對**免疫性血小板減少症 (thrombocytopenia due to immune destruction)** 有效，
但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 免疫性血小板減少症 (thrombocytopenia due to immune destruction) |
| TxGNN 預測分數 | 0.9934 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Benralizumab 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Benralizumab是一種人源化、去岩藻糖化的單株抗體（IgG1，kappa），可直接與人類介白素-5受體α次單元（IL-5Rα）結合，解離常數為11 pM。IL-5受體表達於嗜酸性球及嗜鹼性球的表面。」英文原文："Benralizumab is a humanized afucosylated, monoclonal antibody (IgG1, kappa) that directly binds to the alpha subunit of the human interleukin-5 receptor (IL-5Rα) with a dissociation constant of 11 pM. The IL-5 receptor is expressed on the surface of eosinophils and basophils."（[DailyMed: Fasenra (benralizumab) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=da6aca1a-19ed-44a4-abb7-696c7d58b784)，版本日期 2026-05-13；查閱日期 2026-11-19）。根據已知資訊，benralizumab 是靶向 IL-5 受體 α 的抗體，
其作用是清除嗜酸性球與嗜鹼性球，主要用於嗜酸性球相關的呼吸道疾病。

免疫性血小板減少症的病理機轉以自體抗體與 T 細胞介導的血小板破壞為主。
就目前整理的資料而言，IL-5 受體阻斷與此疾病之間並無明確的機轉連結。
0.9934 的 TxGNN 分數僅代表模型的計算結果，並無任何試驗或文獻佐證，應視為待驗證的假說。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66015 | FASENRA SOLUTION FOR INJECTION IN PRE-FILLED SYRINGE 30MG/1ML | 單一成分 | ASTRAZENECA HONG KONG LIMITED | 有效 |
| HK-67113 | FASENRA SOLUTION FOR INJECTION IN PRE-FILLED PEN 30MG/1ML | 單一成分 | ASTRAZENECA HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

## 安全性考量

- **藥物交互作用**：本次資料僅收錄 1 筆藥理學層面的紀錄，即藥物標靶 IL-5 受體 α 亞單位（IL5RA），並非具臨床意義的藥物間交互作用，且未標示嚴重程度。

其餘安全性資訊（警語、禁忌症）請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測沒有任何直接研究支持，機轉上也缺乏合理連結，證據等級為 L5，僅屬計算層面的假說。

**若要推進需要：**
- 取得完整的作用機轉資料，並釐清 IL-5 受體阻斷與血小板免疫性破壞之間是否存在生物學關聯
- 先進行文獻與前臨床證據的系統性搜尋，確認是否有支持性的病例報告或機轉研究
- 取得香港仿單中的警語與禁忌症，完成安全性初步評估

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Fasenra (benralizumab) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=da6aca1a-19ed-44a4-abb7-696c7d58b784) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

