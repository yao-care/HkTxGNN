---
layout: default
title: Ropeginterferon Alfa-2B
parent: 僅模型預測 (L5)
nav_order: 785
evidence_level: L5
indication_count: 10
monitor_inn: "ROPEGINTERFERON ALFA-2B"
predicted_indications: ["Laubry-Pezzi syndrome", "interventricular septum aneurysm", "genetic syndromic Pierre Robin syndrome", "Pierre Robin syndrome associated with a chromosomal anomaly", "partial deletion of the long arm of chromosome 7", "disorder of fucoglycosan synthesis", "Jeune syndrome situs inversus", "partial deletion of the long arm of chromosome 22", "orofacial clefting syndrome", "pulmonary valve disease"]
last_modified_at: 2026-11-24
description: "Ropeginterferon Alfa-2B：預測新適應症為Laubry-Pezzi 症候群 (Laubry-Pezzi syndrome)（證據等級 L5）。原適應症：知識圖譜記錄的關聯：後天性真性紅血球增多症、漿細胞瘤、紅血球增多症"
---

# Ropeginterferon Alfa-2B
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

## Ropeginterferon alfa-2b：從真性紅血球增多症到 Laubry-Pezzi 症候群
{: .text-alpha }

## 一句話總結

Ropeginterferon alfa-2b 是長效單株聚乙二醇化干擾素，知識圖譜中記錄的相關疾病為真性紅血球增多症（polycythemia vera）等骨髓增生性疾病。
TxGNN 模型預測它可能對 **Laubry-Pezzi 症候群 (Laubry-Pezzi syndrome)** 有效，但目前**沒有任何臨床試驗或直接相關文獻**支持，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜記錄的關聯：後天性真性紅血球增多症、漿細胞瘤、紅血球增多症（香港許可證未載明核准適應症文字） |
| 預測新適應症 | Laubry-Pezzi 症候群 (Laubry-Pezzi syndrome) |
| TxGNN 預測分數 | 0.9993 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ropeginterferon Alfa-2B 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Interferon alfa 屬於第 I 型干擾素類別，其在真性紅血球增多症及原發性血小板增多症中，透過與骨髓中稱為干擾素 α 受體（IFNAR）的跨膜受體結合而發揮細胞效應。與 IFNAR 結合後，會經由活化激酶（特別是 Janus 激酶 1（JAK1）及酪胺酸激酶 2（TYK2））及轉錄活化因子（STAT）蛋白，啟動下游訊號傳導級聯反應。」英文原文："Interferon alfa belongs to the class of type I interferons, which exhibit their cellular effects in polycythemia vera and essential thrombocythemia in the bone marrow by binding to a transmembrane receptor termed interferon alfa receptor (IFNAR). Binding to IFNAR initiates a downstream signaling cascade through the activation of kinases, in particular Janus kinase 1 (JAK1) and tyrosine kinase 2 (TYK2) and activator of transcription (STAT) proteins."（[DailyMed: Besremi (ropeginterferon alfa-2b) prescribing information, PharmaEssentia USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9583405d-53a0-49dc-88eb-5e6384ebabcb)，版本日期 2026-08-25；查閱日期 2026-11-19）。Ropeginterferon alfa-2b 屬於聚乙二醇化干擾素，針對骨髓增生性疾病（如真性紅血球增多症）作用，具免疫調節與抑制異常造血純系的特性。

Laubry-Pezzi 症候群是心室中膈缺損合併主動脈瓣逆流，屬於先天性心臟結構異常。干擾素類藥物無法矯正結構缺陷，兩者之間未找到可信的機轉連結。高分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非生物學證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無針對 Laubry-Pezzi 症候群的相關文獻。

另外，資料中雖有 5 篇 ropeginterferon alfa-2b 的文獻（例如 Low-PV 隨機第 2 期試驗，PMID 33476571），但它們全部研究的是真性紅血球增多症，並非本預測適應症，不能作為此預測的證據。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68864 | BESREMI SOLUTION FOR INJECTION IN PREFILLED SYRINGE 500MCG/1ML | 單一成分 | KLN PHARMA (HONG KONG) LIMITED O/B KLN PHARMA (HONG KONG) LIMITED | 有效 |

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。本報告所整理的資料中，亦未查得藥物交互作用紀錄。

## 結論與下一步

**決策：Hold**

**理由：**
- 本預測沒有任何直接研究支持，證據等級為 L5，且結構性先天心臟缺損與干擾素的作用方向缺乏生物學關聯。
- 高 TxGNN 分數看來是網路鄰近性造成的假訊號，不足以支持投入開發。

**若要推進需要：**
- 取得作用機轉（MOA）資料，並重新評估是否存在任何可信的機轉連結
- 取得香港衛生署仿單的警語與禁忌資料
- 找到直接研究 Laubry-Pezzi 症候群的前臨床或臨床證據；在此之前不建議推進

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Besremi (ropeginterferon alfa-2b) prescribing information, PharmaEssentia USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9583405d-53a0-49dc-88eb-5e6384ebabcb) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

