---
layout: default
title: Codeine Phosphate
parent: 僅模型預測 (L5)
nav_order: 266
evidence_level: L5
indication_count: 3
drugbank_id: DB00318
monitor_inn: "Codeine"
predicted_indications: ["nasal cavity disease", "trigeminal autonomic cephalalgia", "allergic urticaria"]
last_modified_at: 2026-12-22
description: "Codeine Phosphate：預測新適應症為鼻腔疾病 (nasal cavity disease)（證據等級 L5）。香港藥劑製品註冊：345 張（有效 331 張）"
---

# Codeine Phosphate
{: .fs-9 }

證據等級: **L5** | 預測適應症: **3** 個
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

## Codeine Phosphate: 鼻腔疾病 (nasal cavity disease)
{: .text-alpha }

## 一句話總結

Codeine Phosphate 是一種鴉片類藥物，香港有多張含此成分的許可證。
TxGNN 模型預測它可能對**鼻腔疾病 (nasal cavity disease)** 有效，但目前**沒有臨床試驗**，僅有 **1 篇個案報告**，且該報告談的是藥物成分造成鼻腔病變，並非治療證據，因此證據非常薄弱。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 鼻腔疾病 (nasal cavity disease) |
| TxGNN 預測分數 | 0.9993 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 331 張／共 345 張） |
| 許可證數 | 345 張（有效 331 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Codeine Phosphate 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Codeine sulfate 是一種對 mu-類鴉片受體具相對選擇性的類鴉片促效劑，但其親和力遠弱於 morphine。有推測認為 codeine 的止痛特性來自其轉化為 morphine，但確切的止痛作用機轉仍不清楚。」英文原文："Codeine sulfate is an opioid agonist relatively selective for the mu-opioid receptor, but with a much weaker affinity than morphine. The analgesic properties of codeine have been speculated to come from its conversion to morphine, although the exact mechanism of analgesic action remains unknown."（[DailyMed: codeine sulfate prescribing information, Lannett Company, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5819bdf7-300e-45b8-8f3a-447b53656293)，版本日期 2026-01-16；查閱日期 2026-12-22）。已知 Codeine 屬於鴉片類藥物，一般透過 mu 類鴉片受體發揮鎮咳與止痛作用。這些作用與治療鼻腔疾病之間，沒有明確的機轉連結。

唯一相關文獻是一篇 2007 年的個案報告：一名患者的鼻石（rhinolith）形成於一團含可待因與鴉片的異物周圍。這是藥物造成鼻腔病變的案例，並非治療效果的證據。

因此，0.9993 的高分僅代表模型的運算結果，缺乏臨床或機轉證據支持，需審慎看待。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [17315836](https://pubmed.ncbi.nlm.nih.gov/17315836/) | 2007 | 個案報告 | Ear, Nose & Throat Journal | 21 歲男性單側鼻石，核心為包在尼龍中的可待因與鴉片混合硬塊（稱為「opioma」），為藥物導致鼻腔病變，非治療證據 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-05439 | CODEINE PHOSPHATE SYRUP 0.5% | 單一成分 | NEOCHEM PHARMACEUTICAL LABORATORIES LTD. | 有效 |
| HK-12716 | CODEINE PHOSPHATE TAB 30MG | 單一成分 | SYNCO (H.K.) LIMITED | 有效 |
| HK-39770 | COUGH-C SYRUP 23.5MG/5ML | 單一成分 | MARCHING PHARMACEUTICAL LIMITED | 有效 |
| HK-64952 | CODEINE PHOSPHATE LINCTUS 12.5MG/5ML | 單一成分 | MARCHING PHARMACEUTICAL LIMITED | 有效 |

上表列出其中 4 張（共 345 張）。

<!-- licenses:end -->

以上為單一成分的有效許可證。另有多張複方許可證，因其組成不同，不在此用來說明單一成分的核准情形。

---

## 安全性考量

安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗，唯一文獻是藥物造成鼻腔病變的個案報告，證據等級為 L5。
- 鴉片類藥物的藥理作用與鼻腔疾病治療缺乏合理的機轉連結，不建議推進。

**若要推進需要：**
- 取得 Codeine 的作用機轉資料，評估其與鼻腔疾病的機轉關聯
- 取得香港仿單中的警語與禁忌資料，完成安全性評估
- 找到直接研究 Codeine 治療鼻腔疾病的臨床或前臨床證據；在此之前不建議投入資源

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: codeine sulfate prescribing information, Lannett Company, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5819bdf7-300e-45b8-8f3a-447b53656293) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: codeine sulfate prescribing information, Lannett Company, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5819bdf7-300e-45b8-8f3a-447b53656293) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

