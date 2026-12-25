---
layout: default
title: Sirolimus
parent: 僅模型預測 (L5)
nav_order: 817
evidence_level: L5
indication_count: 6
monitor_inn: "SIROLIMUS"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "uterine corpus perivascular epithelioid cell tumor", "benign PEComa", "lung PEComa", "vulva sarcoma"]
last_modified_at: 2026-11-24
description: "Sirolimus：預測新適應症為脂肪肉瘤 (liposarcoma)（證據等級 L5）。香港藥劑製品註冊：3 張（有效 3 張）"
---

# Sirolimus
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

## Sirolimus: 脂肪肉瘤 (liposarcoma)
{: .text-alpha }

## 一句話總結

Sirolimus 是一種 mTOR 抑制劑，目前在香港有單一成分製劑上市。
TxGNN 模型預測它可能對**脂肪肉瘤 (liposarcoma)** 有效，
但目前僅有 **1 個已完成但未公布結果的 Phase 2 單臂試驗**，且尚無已發表研究直接驗證 sirolimus 對脂肪肉瘤的療效，因此證據等級為 L5。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 脂肪肉瘤 (liposarcoma) |
| TxGNN 預測分數 | 0.9989 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Sirolimus 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「FYARRO 中的 sirolimus 為雷帕黴素機制標靶激酶（mTOR，舊稱哺乳動物雷帕黴素標靶）抑制劑。mTOR 是一種絲胺酸蘇胺酸激酶，位於 PI3K/AKT 路徑下游，控制細胞存活、生長及增生等關鍵細胞過程，且常在多種人類癌症中失調。在細胞內，sirolimus 會與親免素 FK 結合蛋白-12（FKBP-12）結合，形成免疫抑制複合物。」英文原文："Sirolimus in FYARRO is an inhibitor of mechanistic target of rapamycin kinase (mTOR, previously known as mammalian target of rapamycin). mTOR, a serine threonine kinase, is downstream of the PI3K/AKT pathway, controls key cellular processes such as cell survival, growth, and proliferation, and is commonly dysregulated in several human cancers. In cells, sirolimus binds to the immunophilin, FK Binding Protein-12 (FKBP-12), to generate an immunosuppressive complex."（[DailyMed: Fyarro (sirolimus) prescribing information, Aadi Bioscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f9bb784-53e2-46f9-a65d-1c6c2a230eaf)，版本日期 2026-09-09；查閱日期 2026-11-19）。根據已知資訊，sirolimus 屬於 mTOR 抑制劑，可抑制 mTORC1。

軟組織肉瘤（包括脂肪肉瘤）已有 mTOR 路徑活化的報告，因此在機轉上，抑制 mTORC1 可能有助於減緩腫瘤生長。這是此預測在生物學上的主要依據。

不過，目前唯一相關的試驗是 sirolimus 與 cyclophosphamide 併用的單臂試驗，無法單獨釐清 sirolimus 的貢獻；其他文獻多為綜述或與器官移植後癌症風險相關的間接研究。整體而言，這仍是待驗證的研究假說。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT02821507](https://clinicaltrials.gov/study/NCT02821507) | Phase 2 | 完成 | 70 | sirolimus 併用 cyclophosphamide，用於轉移性或無法切除的黏液樣脂肪肉瘤與軟骨肉瘤；單臂設計，目前無公布結果 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [16434506](https://pubmed.ncbi.nlm.nih.gov/16434506/) | 2006 | RCT | J Am Soc Nephrol | 腎移植後改用 sirolimus 可降低癌症風險（非脂肪肉瘤研究） |
| [39796641](https://pubmed.ncbi.nlm.nih.gov/39796641/) | 2024 | Review | Cancers | 軟組織肉瘤新興治療進展 |
| [37222206](https://pubmed.ncbi.nlm.nih.gov/37222206/) | 2023 | Review | Curr Opin Oncol | 晚期肉瘤標靶藥物臨床試驗回顧 |
| [20497911](https://pubmed.ncbi.nlm.nih.gov/20497911/) | 2010 | Review | Bull Cancer | 罕見結締組織腫瘤與肉瘤的標靶治療 |
| [26093731](https://pubmed.ncbi.nlm.nih.gov/26093731/) | 2015 | Cohort | Transplant Proc | 腎移植長期免疫抑制患者的癌症篩檢 |

<!-- review:begin hk-lt-20261225-sirolimus-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Sirolimus 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01363752](https://clinicaltrials.gov/study/NCT01363752) | A Study Looking at Kidney Function in Kidney Transplant Recipients Who Are Taking Anti-rejection Medication Including Tacrolimus and With or Without S… | Phase 4 | Completed | 853 | 5441 | 2011-03-08 – 2013-09-18 |
| [NCT00631371](https://clinicaltrials.gov/study/NCT00631371) | Study Comparing Bevacizumab + Temsirolimus vs. Bevacizumab + Interferon-Alfa In Advanced Renal Cell Carcinoma Subjects | Phase 3 | Completed | 791 | Prince of Wales Hospital · Pamela Youde Nethersole Eastern Hospital · Queen Mary Hospital | 2008-04 – 2015-04 |
| [NCT03901001](https://clinicaltrials.gov/study/NCT03901001) | Adjunctive Sirolimus and Oseltamivir Versus Oseltamivir Alone for Treatment of Influenza | Phase 3 | Active Not Recruiting | 160 | Prince of Wales Hospital | 2023-05-08 – 2026-12-31 |
| [NCT01111825](https://clinicaltrials.gov/study/NCT01111825) | Temsirolimus Plus Neratinib for Patients With Metastatic HER2-Amplified or Triple Negative Breast Cancer | Phase 1/2 | Completed | 99 | UNIMED Medical Institute | 2010-04 – 2016-07 |
| [NCT01251458](https://clinicaltrials.gov/study/NCT01251458) | Hepatocellular Carcinoma (HCC)_Torisel_ | Phase 1/2 | Completed | 46 | Department of Clinical Oncology, Prince of Wales Hospital | 2009-10 – 2016-01 |
| [NCT05548023](https://clinicaltrials.gov/study/NCT05548023) | Time-trend Analysis of Clinical Characteristic and Outcomes in Patients With Unprotected Left Main Coronary Artery Disease Treated With PCI Over a 10-… | N/A | Unknown | 500 | The Chinese University of Hong Kong | 2023-12-08 – 2025-02-07 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 6 項，表中列出 6 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-sirolimus-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-50220 | RAPAMUNE TAB 1MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-67922 | RAPAMUNE ORAL SOLUTION 1MG/ML | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-61049 | RAPAMUNE TAB 0.5MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-sirolimus-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Sirolimus 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | sirolimus | 3 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 3 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-sirolimus-1 -->

## 安全性考量

- **藥物交互作用**（共查得 100 筆，以下列出部分主要者）：
  - 重度：Amphotericin B、Amphotericin B（脂質複合物）、Mesalazine、Balsalazide、Clarithromycin
  - 中度：Acarbose、Hydrocortisone、Metformin、Pioglitazone、Dexamethasone、Cimetidine、Aprepitant 等

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
目前沒有已發表的研究直接驗證 sirolimus 對脂肪肉瘤的療效，唯一相關試驗為未公布結果的單臂併用試驗，無法分離 sirolimus 的單獨貢獻，因此證據等級僅為 L5，屬於研究假說階段。

**若要推進需要：**
- 取得 NCT02821507 的結果或相關發表資料，評估療效與安全性
- 設計 sirolimus 用於脂肪肉瘤的對照試驗或進行更完整的文獻回顧
- 補充詳細的作用機轉資料
- 取得原廠仿單的警語、禁忌症與適應症資訊，並評估免疫抑制、感染及藥物交互作用的風險管理

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Fyarro (sirolimus) prescribing information, Aadi Bioscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f9bb784-53e2-46f9-a65d-1c6c2a230eaf) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 6 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

