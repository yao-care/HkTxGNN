---
layout: default
title: Mepolizumab
parent: 僅模型預測 (L5)
nav_order: 563
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Mepolizumab：預測新適應症為免疫性破壞所致血小板減少症 (Thrombocytopenia due to immune destruction)（證據等級 L5）。原適應症：嗜酸性肺炎、肺嗜酸性球增多症"
monitor_inn: "MEPOLIZUMAB"
predicted_indications: ["thrombocytopenia due to immune destruction", "primary release disorder of platelets", "pseudo-von Willebrand disease", "autoimmune thrombocytopenic", "Glanzmann thrombasthenia"]
---

# Mepolizumab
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

## Mepolizumab：免疫性破壞所致血小板減少症
{: .text-alpha }

## 一句話總結

Mepolizumab 是一種抗 IL-5 單株抗體，原本用於嗜酸性肺炎與肺嗜酸性球增多症。
TxGNN 模型預測它可能對**免疫性破壞所致血小板減少症 (Thrombocytopenia due to immune destruction)** 有效，
但目前**沒有臨床試驗**，僅有 **1 篇病例報告**，證據非常薄弱。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 嗜酸性肺炎、肺嗜酸性球增多症 |
| 預測新適應症 | 免疫性破壞所致血小板減少症 (Thrombocytopenia due to immune destruction) |
| TxGNN 預測分數 | 0.9966 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Mepolizumab 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Mepolizumab是一種IL-5拮抗劑（IgG1 kappa）。IL-5是負責嗜酸性白血球生長與分化、招募、活化及存活的主要細胞激素。Mepolizumab以100 pM的解離常數與IL-5結合，透過阻斷IL-5與表現於嗜酸性白血球細胞表面之IL-5受體複合體alpha鏈的結合，抑制IL-5的生物活性。」英文原文："Mepolizumab is an IL-5 antagonist (IgG1 kappa). IL-5 is the major cytokine responsible for the growth and differentiation, recruitment, activation, and survival of eosinophils. Mepolizumab binds to IL-5 with a dissociation constant of 100 pM, inhibiting the bioactivity of IL-5 by blocking its binding to the alpha chain of the IL-5 receptor complex expressed on the eosinophil cell surface."（[DailyMed: Nucala (mepolizumab) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fefb887c-e4ac-431e-8893-e9d1a5a63fea)，版本日期 2025-08-06；查閱日期 2026-11-19）。已知 Mepolizumab 是抗 IL-5 單株抗體，透過中和 IL-5 來減少嗜酸性球，因此在嗜酸性球相關疾病中有療效基礎。

原適應症（嗜酸性肺炎、肺嗜酸性球增多症）都以嗜酸性球過多為特徵。但免疫性血小板減少症的主要機轉是自體抗體介導的血小板清除與巨核細胞生成受損，與 IL-5 / 嗜酸性球路徑沒有已確立的關聯。

唯一的連結來自一篇病例報告：一名對類固醇無反應的嗜酸性球增多免疫異常患者，使用 Mepolizumab 並合併其他治療後，同時伴隨混合型血栓性微血管病變改善。該報告中的免疫性血球異常較可能繼發於嗜酸性球增多狀態，而非原發性免疫性血小板減少症。因此 0.997 的高分應視為計算預測，不代表生物學上的實證支持。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [28648630](https://pubmed.ncbi.nlm.nih.gov/28648630/) | 2018 | 病例報告 | Blood Cells Mol Dis | 類固醇無反應的嗜酸性球增多免疫異常，使用 Mepolizumab 後緩解，並伴隨混合型血栓性微血管病變改善 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66838 | NUCALA SOLUTION FOR INJECTION IN PRE-FILLED PEN 100MG/1ML | 單一成分 | GLAXOSMITHKLINE LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-mepolizumab-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Mepolizumab 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | mepolizumab | 1 |
| 註冊證持有商 | GLAXOSMITHKLINE LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-mepolizumab-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有臨床試驗，僅有 1 篇病例報告，且該報告中的血球異常可能繼發於嗜酸性球增多，並非原發性免疫性血小板減少症。
- IL-5 阻斷與血小板免疫性破壞之間缺乏已知機轉連結，高 TxGNN 分數僅是模型預測。

**若要推進需要：**
- 補充完整的作用機轉資料，釐清 IL-5 / 嗜酸性球與血小板破壞是否有任何關聯
- 取得香港原廠仿單的警語、禁忌與核准適應症
- 先以回顧性病例整理或機轉研究評估，再考慮是否值得設計探索性臨床試驗
- 排名第 2 至第 5 的預測（血小板釋放障礙、偽性血管性血友病、自體免疫性血小板減少、Glanzmann 血小板無力症）同樣缺乏支持證據，且多為先天性血小板缺陷，與 IL-5 機轉無明顯關聯，不建議優先投入

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Nucala (mepolizumab) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fefb887c-e4ac-431e-8893-e9d1a5a63fea) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

