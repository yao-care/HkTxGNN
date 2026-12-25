---
layout: default
title: Teprotumumab
parent: 僅模型預測 (L5)
nav_order: 861
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Teprotumumab：預測新適應症為monosomy X（證據等級 L5）。原適應症：內分泌性眼球突出（endocrine exophthalmos）"
monitor_inn: "Teprotumumab"
predicted_indications: ["monosomy X", "esophageal varices without bleeding", "esophageal varices with bleeding", "mixed gonadal dysgenesis", "mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies", "Turner syndrome due to structural X chromosome anomalies", "mosaic monosomy X", "sex chromosome disorder of sex development", "varicose disease", "X chromosome number anomaly"]
---

# Teprotumumab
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

## Teprotumumab：從內分泌性眼球突出到 monosomy X（透納氏症相關）
{: .text-alpha }

## 一句話總結

Teprotumumab 是一種 IGF-1R 抑制型單株抗體，原本用於內分泌性眼球突出（甲狀腺眼病相關）。
TxGNN 模型預測它可能對 **monosomy X (Monosomy X)** 有效，但目前**沒有任何臨床試驗或文獻**支持這個方向，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 內分泌性眼球突出（endocrine exophthalmos） |
| 預測新適應症 | monosomy X |
| TxGNN 預測分數 | 0.9979 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Teprotumumab 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Teprotumumab-trbw 在甲狀腺眼疾病患者中的作用機轉尚未完全釐清。Teprotumumab-trbw 會與 IGF-1R 結合，並阻斷其活化及訊號傳遞。」英文原文："Teprotumumab-trbw's mechanism of action in patients with Thyroid Eye Disease has not been fully characterized. Teprotumumab-trbw binds to IGF-1R and blocks its activation and signaling."（[DailyMed: Tepezza (teprotumumab) prescribing information, Horizon Therapeutics USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e6c54a1-cefd-4a5b-a855-ab9f268b6cce)，版本日期 2026-09-28；查閱日期 2026-11-19）。根據已知資訊，Teprotumumab 是 IGF-1R 抑制型單株抗體，在內分泌性眼球突出中透過阻斷眼眶纖維母細胞的 IGF-1R 訊號發揮作用。

Monosomy X（透納氏症）的特徵為身材矮小與性腺發育不全，與 GH/IGF-1 軸的生長調控有關，這可能是模型產生關聯的原因。然而，阻斷 IGF-1R 在機轉上預期會抑制而非促進生長，與治療目標相反。因此這個預測缺乏明確的合理機轉；其分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非生物學證據。

其他排名前 10 的預測（食道靜脈曲張、混合性性腺發育不全、粒線體氧化磷酸化疾病、靜脈曲張等）同樣沒有機轉依據或臨床證據。其中多項為 X 染色體異常或性染色體發育異常的相近疾病，分數高度集中，顯示這些分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非各自獨立的生物學證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68834 | TEPEZZA POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 500MG | 單一成分 | AMGEN HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-teprotumumab-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Teprotumumab 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | teprotumumab | 1 |
| 註冊證持有商 | AMGEN HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-teprotumumab-1 -->

## 安全性考量

- **藥物交互作用**：本次彙整的資料顯示共 45 筆交互作用紀錄，其中列出的項目皆為中度（Moderate），主要為降血糖藥物，例如：
  - 雙胍類／TZD 類：Metformin、Pioglitazone
  - SGLT2 抑制劑：Canagliflozin、Dapagliflozin、Empagliflozin、Ertugliflozin
  - DPP-4 抑制劑：Alogliptin、Saxagliptin、Linagliptin
  - GLP-1 類：Albiglutide、Dulaglutide、Semaglutide、Exenatide
  - 磺醯脲類：Chlorpropamide、Glimepiride、Glipizide、Glyburide、Acetohexamide
  - 其他：Acarbose、人類胰島素

  與降血糖藥物併用時，宜留意血糖變化並加強監測。

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自模型（證據等級 L5），沒有臨床試驗或文獻佐證。
- IGF-1R 阻斷在機轉上與透納氏症的生長需求相反，且排名前 10 的預測皆無合理的機轉依據。

**若要推進需要：**
- 取得香港衛生署的藥品仿單（警語、禁忌症與核准適應症），完成安全性初篩
- 補充詳細的作用機轉資料（MOA）
- 針對 monosomy X 進行機轉與前臨床研究，確認是否存在合理的生物學連結
- 若仍無支持證據，建議改為評估排名較後、但機轉更接近 IGF-1R 訊號的其他候選適應症

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Tepezza (teprotumumab) prescribing information, Horizon Therapeutics USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e6c54a1-cefd-4a5b-a855-ab9f268b6cce) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

