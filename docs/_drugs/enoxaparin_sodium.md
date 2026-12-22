---
layout: default
title: Enoxaparin Sodium
parent: 僅模型預測 (L5)
nav_order: 382
evidence_level: L5
indication_count: 1
drugbank_id: DB01225
monitor_inn: "Enoxaparin"
predicted_indications: ["thrombophilia due to protein C deficiency, autosomal recessive"]
last_modified_at: 2026-12-22
description: "Enoxaparin Sodium：預測新適應症為隱性遺傳蛋白質 C 缺乏所致血栓形成傾向 (thrombophilia due to protein C deficiency, autosomal recessive)（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Enoxaparin Sodium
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

## Enoxaparin Sodium: 隱性遺傳蛋白質 C 缺乏所致血栓形成傾向 (thrombophilia due to protein C deficiency, autosomal recessive)
{: .text-alpha }

## 一句話總結

Enoxaparin Sodium 是一種低分子量肝素類抗凝血劑。
TxGNN 模型預測它可能對**隱性遺傳蛋白質 C 缺乏所致血栓形成傾向 (thrombophilia due to protein C deficiency, autosomal recessive)** 有效，
但目前**沒有臨床試驗和文獻**支持，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 隱性遺傳蛋白質 C 缺乏所致血栓形成傾向 (thrombophilia due to protein C deficiency, autosomal recessive) |
| TxGNN 預測分數 | 0.9958 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Enoxaparin Sodium 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Enoxaparin是一種具有抗血栓特性的低分子量肝素。」英文原文："Enoxaparin is a low molecular weight heparin which has antithrombotic properties."（[DailyMed: Lovenox (enoxaparin sodium) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5017a927-2a24-4f27-89f9-27c805bf7d59)，版本日期 2026-05-28；查閱日期 2026-12-22）。依一般藥理知識，Enoxaparin 是低分子量肝素，可增強抗凝血酶 III 的作用，並抑制第 Xa 因子（對凝血酶的抑制較弱）。

蛋白質 C 缺乏會使第 Va 與第 VIIIa 因子無法被有效去活化，導致凝血酶生成過多、處於血栓前狀態。抗凝血治療在機轉上可對抗這種過量的凝血酶生成，因此模型給出高分在機轉上說得通。

臨床上還有幾點值得注意：
- 使用維生素 K 拮抗劑起始治療時，此族群有華法林相關皮膚壞死的風險，因此以注射型抗凝血劑作為過渡治療具有相關性。
- 嚴重的同型合子或複合異型合子疾病（新生兒猛爆性紫斑）通常以蛋白質 C 濃縮製劑為主要治療，Enoxaparin 較可能是輔助角色，而非首選。
- 以上屬於預測訊號，尚無本次資料中的研究佐證，需透過系統性文獻搜尋加以確認。

## 臨床試驗證據

目前無相關臨床試驗登記

## 文獻證據

目前無相關文獻

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-38403 | CLEXANE INJ 20MG/0.2ML | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |
| HK-38404 | CLEXANE INJ 40MG | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
此預測目前僅有模型分數（0.9958），沒有任何臨床試驗或文獻直接研究這個疾病，證據等級為 L5。機轉上雖合理，但仍不足以支持推進。

**若要推進需要：**
- 進行系統性文獻搜尋，確認肝素類抗凝血劑在先天性蛋白質 C 缺乏中的實際使用證據
- 取得香港衛生署仿單的警語與禁忌資料，完成安全性篩選
- 補齊詳細的作用機轉資料（例如查詢 DrugBank）
- 釐清與蛋白質 C 濃縮製劑、維生素 K 拮抗劑的合併或過渡使用情境，並評估給藥途徑的相容性

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Lovenox (enoxaparin sodium) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5017a927-2a24-4f27-89f9-27c805bf7d59) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Lovenox (enoxaparin sodium) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5017a927-2a24-4f27-89f9-27c805bf7d59) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

