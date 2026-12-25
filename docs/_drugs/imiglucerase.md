---
layout: default
title: Imiglucerase
parent: 僅模型預測 (L5)
nav_order: 462
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "Imiglucerase"
predicted_indications: ["Hurler syndrome", "Scheie syndrome", "benign neoplasm of adrenal gland", "autosomal ichthyosis syndrome with fatal disease course", "cholesteryl ester storage disease"]
description: "Imiglucerase：預測新適應症為Hurler 症候群 (Hurler syndrome)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Imiglucerase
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

## Imiglucerase: Hurler 症候群 (Hurler syndrome)
{: .text-alpha }

## 一句話總結

Imiglucerase 是重組人類葡萄糖腦苷脂酶（glucocerebrosidase），原本用於戈謝氏症（Gaucher disease）的酵素替代療法。
TxGNN 模型預測它可能對 **Hurler 症候群 (Hurler syndrome)** 有效，但目前**沒有臨床試驗**，僅有 **1 篇**一般性的溶小體儲積症酵素替代療法回顧文獻，證據非常薄弱。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Hurler 症候群 (Hurler syndrome) |
| TxGNN 預測分數 | 0.9952 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Imiglucerase 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「高雪氏症（Gaucher disease）的特徵為 β-葡萄糖腦苷脂酶活性缺乏，導致葡萄糖腦苷脂蓄積於多種組織，包括肝臟、脾臟及骨髓。imiglucerase 上的甘露糖可媒介其與包括巨噬細胞在內的細胞結合並被細胞內化。」英文原文："Gaucher disease is characterized by a deficiency of β-glucocerebrosidase activity, which results in accumulation of glucocerebroside in various tissues including liver, spleen, and bone marrow. The mannose sugars on imiglucerase mediate binding to and internalization by cells including macrophages."（[DailyMed: Cerezyme (imiglucerase) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=df60f030-866b-4374-a31f-8ae3f6b45c38)，版本日期 2026-08-27；查閱日期 2026-11-19）。已知 Imiglucerase 是重組葡萄糖腦苷脂酶，用於補充戈謝氏症患者缺乏的酵素，分解累積的葡萄糖腦苷脂（glucosylceramide）。

Hurler 症候群（黏多醣症 I 型，MPS I）則是 α-L-艾杜糖醛酸酶（alpha-L-iduronidase）缺乏所致，累積的受質是醣胺聚醣（glycosaminoglycans）。Imiglucerase 作用的受質與此完全不同，**無法取代缺乏的酵素**，因此沒有直接的機轉依據。兩者唯一的關聯是「同屬溶小體儲積症、皆可採酵素替代療法」這個類別概念。

高預測分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非真實的生物學證據。MPS I 已有專一的核准酵素替代療法（laronidase）。

同一份回顧文獻也用來支持 Scheie 症候群（MPS I 的較輕型）的預測，其限制相同。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [21211680](https://pubmed.ncbi.nlm.nih.gov/21211680/) | 2010 | Review | La Revue de medecine interne | 回顧溶小體儲積症的酵素替代療法發展，從戈謝氏症的 alglucerase 到重組 imiglucerase，以及法布瑞氏症等；屬間接證據，未直接針對 Hurler 症候群 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-60392 | CEREZYME POWDER FOR CONCENTRATE FOR SOLUTION FOR INF 400IU | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

製造商為 SANOFI HONG KONG LIMITED。

<!-- review:begin hk-lf-20261225-imiglucerase-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Imiglucerase 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | imiglucerase | 1 |
| 註冊證持有商 | SANOFI HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-imiglucerase-1 -->

## 安全性考量

- **藥物交互作用**：資料庫查得 1 筆中度（Moderate）交互作用，對象為 **Miglustat**（來源：DDInter）。

其他警語與禁忌症資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- Imiglucerase 與 Hurler 症候群缺乏的酵素不同，沒有機轉依據，也沒有任何臨床試驗，僅有一篇間接的回顧文獻。高預測分數可能只是模型的網路鄰近性假象。
- 此疾病已有專一的酵素替代療法，沒有明顯的未滿足需求支持以 imiglucerase 取代。

**若要推進需要：**
- 取得 Imiglucerase 作用機轉的完整資料
- 前臨床證據，證明其對 α-L-艾杜糖醛酸酶缺乏的受質有任何作用（目前機轉上不成立）
- 取得香港仿單的警語與禁忌症資料
- 如需在其他預測適應症中尋找方向，現有證據以「伴隨骨骼表現的溶小體儲積症」最多，但該文獻幾乎全是針對原適應症戈謝氏症，並非真正的新適應症

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Cerezyme (imiglucerase) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=df60f030-866b-4374-a31f-8ae3f6b45c38) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

