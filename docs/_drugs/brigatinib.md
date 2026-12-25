---
layout: default
title: Brigatinib
parent: 僅模型預測 (L5)
nav_order: 128
evidence_level: L5
indication_count: 9
monitor_inn: "BRIGATINIB"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "hamartoma of lung", "lung benign neoplasm", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "lung germ cell tumor", "pulmonary sulcus neoplasm", "junctional epidermolysis bullosa", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome"]
last_modified_at: 2026-11-24
description: "Brigatinib：預測新適應症為牙齦纖維瘤病 (fibromatosis, gingival)（證據等級 L5）。香港藥劑製品註冊：3 張（有效 3 張）"
---

# Brigatinib
{: .fs-9 }

證據等級: **L5** | 預測適應症: **9** 個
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

## Brigatinib：ALK/EGFR/FAK 多重激酶抑制劑 → 牙齦纖維瘤病 (fibromatosis, gingival)
{: .text-alpha }

## 一句話總結

Brigatinib 是一種口服的多重酪胺酸激酶抑制劑（以 ALK 為主要標靶）。
TxGNN 模型預測它可能對**牙齦纖維瘤病 (fibromatosis, gingival)** 有效，
但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 牙齦纖維瘤病 (fibromatosis, gingival) |
| TxGNN 預測分數 | 0.9989 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Brigatinib 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Brigatinib是一種酪胺酸激酶抑制劑（TKI），於臨床可達到的濃度下，在體外對多種激酶具有活性，包括ALK、ROS1、類胰島素生長因子-1受體（IGF-1R）及FLT-3，以及EGFR缺失及點突變。在體外及體內分析中，brigatinib可抑制ALK的自體磷酸化，以及ALK所媒介的下游訊息傳遞蛋白STAT3、AKT、ERK1/2及S6的磷酸化。」英文原文："Brigatinib is a tyrosine kinase inhibitor (TKI) with in vitro activity at clinically achievable concentrations against multiple kinases including ALK, ROS1, insulin-like growth factor-1 receptor (IGF-1R), and FLT-3 as well as EGFR deletion and point mutations. Brigatinib inhibited autophosphorylation of ALK and ALK-mediated phosphorylation of the downstream signaling proteins STAT3, AKT, ERK1/2, and S6 in in vitro and in vivo assays."（[DailyMed: Alunbrig (brigatinib) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0fe9ff20-d402-41f3-bc1e-7002ea7007db)，版本日期 2026-01-12；查閱日期 2026-11-19）。已知 brigatinib 是以 ALK 為主要標靶的激酶抑制劑，同時也抑制 EGFR、FAK 等激酶。

就目前整理的資料而言，ALK、EGFR、FAK 等激酶的抑制作用與牙齦纖維瘤病之間，並沒有已確認的機轉關聯。這個預測分數很高（0.9989），但屬於模型輸出，不能視為藥理上的合理性證明。

因此，這項預測目前只能視為待驗證的假說。若要推進，需要先建立牙齦纖維組織增生與相關激酶訊號路徑之間的生物學連結。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin hk-lt-20261225-brigatinib-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Brigatinib 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT02737501](https://clinicaltrials.gov/study/NCT02737501) | ALTA-1L Study: A Study of Brigatinib Versus Crizotinib in Anaplastic Lymphoma Kinase Positive (ALK+) Advanced Non-small Cell Lung Cancer (NSCLC) Parti… | Phase 3 | Completed | 275 | Tuen Mun Hospital · Queen Mary Hospital · Queen Elizabeth Hospital | 2016-05-26 – 2021-01-29 |
| [NCT03596866](https://clinicaltrials.gov/study/NCT03596866) | A Study of Brigatinib Compared to Alectinib in Adults With Non-Small-Cell Lung Cancer | Phase 3 | Completed | 248 | Pamela Youde Nethersole Eastern Hospital · Humanity and Health Research Centre · Queen Mary Hospital，另有 2 間 | 2019-04-19 – 2024-09-18 |
| [NCT03535740](https://clinicaltrials.gov/study/NCT03535740) | A Study of Brigatinib in Participants With Anaplastic Lymphoma Kinase-Positive (ALK+), Advanced Non-Small-Cell Lung Cancer (NSCLC) Progressed on Alect… | Phase 2 | Completed | 103 | Prince of Wales Hospital · Queen Mary Hospital · Queen Elizabeth Hospital，另有 1 間 | 2019-01-31 – 2024-08-21 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 3 項，表中列出 3 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-brigatinib-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66121 | ALUNBRIG TABLETS 90MG | 單一成分 | TAKEDA PHARMACEUTICALS (HONG KONG) LIMITED | 有效 |
| HK-66119 | ALUNBRIG TABLETS 180MG | 單一成分 | TAKEDA PHARMACEUTICALS (HONG KONG) LIMITED | 有效 |
| HK-66120 | ALUNBRIG TABLETS 30MG | 單一成分 | TAKEDA PHARMACEUTICALS (HONG KONG) LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-brigatinib-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Brigatinib 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | brigatinib | 3 |
| 註冊證持有商 | TAKEDA PHARMACEUTICALS (HONG KONG) LIMITED | 3 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-brigatinib-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（激酶抑制劑） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單的警語與注意事項 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

## 安全性考量

- **藥物交互作用**：本次彙整的資料共記錄 100 筆交互作用，以下為其中部分。
  - **重大 (Major)**：Aprepitant、Dexamethasone、Clarithromycin
  - **中度 (Moderate)**：Famotidine、Ranitidine、Rabeprazole、Cimetidine、Metformin、Pioglitazone、Loperamide、Morphine 等

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 這項預測僅來自模型分數，沒有臨床試驗或文獻直接研究牙齦纖維瘤病，證據等級為 L5。
- ALK/EGFR/FAK 抑制與牙齦纖維瘤病之間沒有已知的機轉關聯。

**若要推進需要：**
- 補充 brigatinib 的作用機轉資料，並探討其與牙齦纖維組織增生的生物學關聯
- 進行前臨床研究（如細胞或動物模型）驗證可行性
- 取得香港原廠仿單，確認警語、禁忌症與核准適應症內容
- 評估全身性激酶抑制劑用於良性局部病變的風險效益

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Alunbrig (brigatinib) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0fe9ff20-d402-41f3-bc1e-7002ea7007db) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 3 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

