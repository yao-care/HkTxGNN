---
layout: default
title: Tildrakizumab
parent: 僅模型預測 (L5)
nav_order: 878
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Tildrakizumab：預測新適應症為嚴重非增殖性糖尿病視網膜病變 (severe nonproliferative diabetic retinopathy)（證據等級 L5）。原適應症：資料中未載明"
monitor_inn: "TILDRAKIZUMAB"
predicted_indications: ["severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "diabetic cataract", "drug-induced osteoporosis"]
---

# Tildrakizumab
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

## Tildrakizumab：從（原適應症資料缺漏）到嚴重非增殖性糖尿病視網膜病變
{: .text-alpha }

## 一句話總結

Tildrakizumab 是一種抗 IL-23 p19 的單株抗體，在香港已有上市許可證，但目前資料中未載明其原適應症。
TxGNN 模型預測它可能對**嚴重非增殖性糖尿病視網膜病變 (severe nonproliferative diabetic retinopathy)** 有效，
但目前**沒有任何臨床試驗或文獻**支持，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 資料中未載明 |
| 預測新適應症 | 嚴重非增殖性糖尿病視網膜病變 (severe nonproliferative diabetic retinopathy) |
| TxGNN 預測分數 | 0.9963 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

其他 TxGNN 預測的適應症（皆為 L5、建議 Hold）：

| 排名 | 預測適應症 | TxGNN 分數 |
|------|-----------|-----------|
| 2 | 糖尿病視網膜病變 (diabetic retinopathy) | 0.9953 |
| 3 | 糖尿病白內障 (diabetic cataract) | 0.9921 |
| 4 | 藥物引起的骨質疏鬆 (drug-induced osteoporosis) | 0.9920 |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Tildrakizumab 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Tildrakizumab 是一種人源化 IgG1/k 單株抗體，可選擇性結合 IL-23 的 p19 次單元，並抑制其與 IL-23 受體的交互作用。IL-23 是一種天然存在的細胞激素，參與發炎及免疫反應。」英文原文："Tildrakizumab is a humanized IgG1/k monoclonal antibody that selectively binds to the p19 subunit of IL-23 and inhibits its interaction with the IL-23 receptor. IL-23 is a naturally occurring cytokine that is involved in inflammatory and immune responses."（[DailyMed: Ilumya (tildrakizumab-asmn) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6a322bb-51b9-4f0e-8642-62a9682ffcde)，版本日期 2026-11-02；查閱日期 2026-11-19）。已知 Tildrakizumab 是一種針對 IL-23 p19 次單位的單株抗體，可阻斷 IL-23/IL-17 發炎路徑。

有研究提出，慢性低度發炎（包括 IL-23/IL-17 軸的活性）可能參與糖尿病視網膜病變中的視網膜微血管損傷，但這個連結目前**僅屬推測**。糖尿病視網膜病變 (rank 2) 與此預測高度重疊，並非獨立的證據。

此預測的限制很明顯：
- 唯一支持是模型的高分，沒有臨床試驗或文獻。
- 大分子單株抗體經全身給藥後，眼部穿透性有限。
- 現有標準治療（抗 VEGF、雷射、皮質類固醇）的證據遠比此預測強。

其他預測的合理性也偏低：糖尿病白內障主要由多元醇路徑活化、滲透壓與氧化壓力造成，與 IL-23 抑制沒有明確關聯；其分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非生物學證據。藥物引起的骨質疏鬆方面，IL-23/IL-17 軸雖可經 RANKL 促進破骨細胞生成，但此類骨質疏鬆主要由成骨細胞/骨細胞的直接影響與鈣代謝造成，IL-23 的角色證據薄弱。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-67428 | ILUMETRI SOLUTION FOR INJECTION IN PRE-FILLED SYRINGE 100MG/1ML | 單一成分 | SKY UNITED TRADING LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-tildrakizumab-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Tildrakizumab 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | tildrakizumab | 1 |
| 註冊證持有商 | SKY UNITED TRADING LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-tildrakizumab-1 -->

## 安全性考量

- **藥物交互作用**：已查詢到 78 筆交互作用紀錄，以下為部分重點。
  - **重度 (Major)**：Adalimumab、Baricitinib、Certolizumab pegol、Cladribine
  - **中度 (Moderate)**：Roflumilast、Tacrolimus、Azathioprine、Cyclosporine、Anakinra、Canakinumab、Alefacept、Alemtuzumab、Denosumab，以及部分疫苗（破傷風類毒素、炭疽疫苗、霍亂活疫苗）
  - **輕度 (Minor)**：各種鋅製劑（硫酸鋅、醋酸鋅、葡萄糖酸鋅、氯化鋅）

  整體而言，多數重度與中度交互作用涉及其他免疫抑制劑或生物製劑，合併使用時需留意免疫抑制疊加。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 所有預測適應症都只有 TxGNN 模型分數支持，沒有臨床試驗或文獻，證據等級為 L5。
- 機轉連結偏推測，且單株抗體的眼部穿透性有限，現有標準治療的證據遠較強。

**若要推進需要：**
- 補齊香港許可證的核准適應症與仿單內容（警語、禁忌症）
- 補充詳細的作用機轉資料（MOA）
- 針對 IL-23/IL-17 軸在糖尿病視網膜病變的前臨床或機轉研究
- 評估全身給藥的眼部暴露量，或考慮局部給藥的可行性
- 進一步檢視是否有任何臨床前或早期臨床訊號，再重新評估

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Ilumya (tildrakizumab-asmn) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6a322bb-51b9-4f0e-8642-62a9682ffcde) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

