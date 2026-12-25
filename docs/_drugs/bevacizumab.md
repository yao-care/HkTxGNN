---
layout: default
title: Bevacizumab
parent: 僅模型預測 (L5)
nav_order: 117
evidence_level: L5
indication_count: 10
monitor_inn: "Bevacizumab"
predicted_indications: ["epiglottis neoplasm", "benign neoplasm of tongue", "tumor of testis and paratestis", "benign neoplasm of hypopharynx", "benign neoplasm of floor of mouth", "cervical neuroblastoma", "cystic neoplasm", "nasal cavity inverting papilloma", "mesenchymoma", "schwannoma of jugular foramen"]
last_modified_at: 2026-11-24
description: "Bevacizumab：預測新適應症為會厭腫瘤 (epiglottis neoplasm)（證據等級 L5）。香港藥劑製品註冊：10 張（有效 10 張）"
---

# Bevacizumab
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

## Bevacizumab：VEGF-A 抗體（抗血管新生單株抗體）→ 會厭腫瘤 (epiglottis neoplasm)
{: .text-alpha }

## 一句話總結

Bevacizumab 是一種針對 VEGF-A 的單株抗體，在香港已有多張有效許可證。
TxGNN 模型預測它可能對**會厭腫瘤 (epiglottis neoplasm)** 有效，
但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 會厭腫瘤 (epiglottis neoplasm) |
| TxGNN 預測分數 | 0.9990 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 10 張／共 10 張） |
| 許可證數 | 10 張（有效 10 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Bevacizumab 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Bevacizumab 產品會與 VEGF 結合，並阻止 VEGF 與其位於內皮細胞表面的受體（Flt-1 及 KDR）交互作用。在血管新生的體外模型中，VEGF 與其受體的交互作用會導致內皮細胞增生及新血管形成。」英文原文："Bevacizumab products bind VEGF and prevent the interaction of VEGF to its receptors (Flt-1 and KDR) on the surface of endothelial cells. The interaction of VEGF with its receptors leads to endothelial cell proliferation and new blood vessel formation in in vitro models of angiogenesis."（[DailyMed: Vegzelma (bevacizumab-adcd) prescribing information, CELLTRION USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4cdcccda-7b9a-49d0-ac50-f4605a3c0ebe)，版本日期 2026-08-21；查閱日期 2026-11-19）。就已知資訊，Bevacizumab 是抗 VEGF-A 的單株抗體，可阻斷 VEGF-A 訊號，理論上能抑制腫瘤血管新生。

頭頸部腫瘤的生長常依賴新生血管，因此從機轉上推論，抗 VEGF 療法可能對會厭部位的腫瘤有作用。不過這僅是機轉層面的合理推測，並非來自針對會厭腫瘤的實際研究。

此預測的 TxGNN 分數為 0.9990，但目前沒有針對此疾病的臨床試驗或文獻佐證，因此證據等級僅為 L5。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin hk-lt-20261225-bevacizumab-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Bevacizumab 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00451906](https://clinicaltrials.gov/study/NCT00451906) | A Study of Avastin (Bevacizumab) in Combination With Platinum-Containing Chemotherapy in Patients With Advanced or Recurrent Non-Squamous Cell Lung Ca… | Phase 4 | Completed | 2252 | Hong Kong · Shatin | 2006-08 – 2009-06 |
| [NCT00625898](https://clinicaltrials.gov/study/NCT00625898) | BETH Study: Treatment of HER2 Positive Breast Cancer With Chemotherapy Plus Trastuzumab vs Chemotherapy Plus Trastuzumab Plus Bevacizumab | Phase 3 | Terminated | 3509 | Prince of Wales Hospital · Queen Elizabeth Hospital | 2008-04 – 2014-07 |
| [NCT00528567](https://clinicaltrials.gov/study/NCT00528567) | BEATRICE Study: A Study of Bevacizumab (Avastin) Adjuvant Therapy in Triple Negative Breast Cancer | Phase 3 | Completed | 2591 | Hong Kong | 2007-12 – 2014-06 |
| [NCT00448591](https://clinicaltrials.gov/study/NCT00448591) | A Study of Avastin (Bevacizumab) Plus Taxane-Based Therapy in Patients With Locally Recurrent or Metastatic Breast Cancer. | Phase 3 | Completed | 2296 | Hong Kong | 2006-09 – 2013-02 |
| [NCT00069095](https://clinicaltrials.gov/study/NCT00069095) | A Study of Capecitabine (Xeloda) and Bevacizumab as a First-line Therapy in Patients With Metastatic Colorectal Cancer | Phase 3 | Completed | 2035 | Hong Kong | 2003-07 – 2009-04 |
| [NCT02753127](https://clinicaltrials.gov/study/NCT02753127) | A Study of Napabucasin (BBI-608) in Combination With FOLFIRI in Adult Patients With Previously Treated Metastatic Colorectal Cancer | Phase 3 | Completed | 1253 | Pamela Youde Nethersole Eastern Hospital · Queen Mary Hospital | 2016-06 – 2021-05-12 |
| [NCT06921785](https://clinicaltrials.gov/study/NCT06921785) | Phase III Study of Rilvegostomig in Combination With Bevacizumab With or Without Tremelimumab as First-line Treatment of Hepatocellular Carcinoma | Phase 3 | Recruiting | 1220 | Research Site | 2025-05-06 – 2030-09-30 |
| [NCT00257608](https://clinicaltrials.gov/study/NCT00257608) | A Study Comparing Bevacizumab Therapy With or Without Erlotinib for First-Line Treatment of Non-Small Cell Lung Cancer (ATLAS) | Phase 3 | Completed | 1145 | Princess Margaret Hospital · Queen Elizabeth Hospital · Queen Mary Hospital，另有 1 間 | 2006-01 – 2014-11 |
| [NCT00806923](https://clinicaltrials.gov/study/NCT00806923) | A Study of Avastin (Bevacizumab) in Patients With Non-Squamous Non-Small Cell Lung Cancer (NSCLC) | Phase 3 | Completed | 1044 | Hong Kong | 2005-02 – 2011-02 |
| [NCT01239732](https://clinicaltrials.gov/study/NCT01239732) | A Study of the Addition of Avastin (Bevacizumab) to Carboplatin and Paclitaxel Therapy in Patients With Ovarian Cancer | Phase 3 | Completed | 1021 | Hong Kong | 2010-12 – 2015-03 |
| [NCT07549412](https://clinicaltrials.gov/study/NCT07549412) | A Study of Precemtabart Tocentecan With or Without Bevacizumab Compared to Trifluridine/Tipiracil Plus Bevacizumab in Participants With Previously Tre… | Phase 3 | Recruiting | 1020 | The Chinese University of Hong Kong (CUHK) - Prince of Wales Hospital (PWH) | 2026-05-06 – 2029-10-16 |
| [NCT03178552](https://clinicaltrials.gov/study/NCT03178552) | A Study to Evaluate the Efficacy and Safety of Multiple Targeted Therapies as Treatments for Participants With Non-Small Cell Lung Cancer (NSCLC) | Phase 2/3 | Active Not Recruiting | 1000 | Queen Mary Hospital · Prince of Wales Hosp | 2017-09-22 – 2027-06-30 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 44 項，表中列出 12 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-bevacizumab-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-67028 | MVASI CONCENTRATE FOR SOLUTION FOR INFUSION 100MG/4ML | 單一成分 | AMGEN HONG KONG LIMITED | 有效 |
| HK-59450 | AVASTIN ROCHE CONCENTRATE FOR SOLN FOR INFUSION 100MG/4ML | 單一成分 | ROCHE HONG KONG LIMITED | 有效 |
| HK-67029 | MVASI CONCENTRATE FOR SOLUTION FOR INFUSION 400MG/16ML | 單一成分 | AMGEN HONG KONG LIMITED | 有效 |
| HK-56638 | AVASTIN ROCHE INJ 100MG/4ML | 單一成分 | ROCHE HONG KONG LIMITED | 有效 |
| HK-56637 | AVASTIN ROCHE INJ 400MG/16ML | 單一成分 | ROCHE HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 10 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-bevacizumab-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Bevacizumab 在資料中有 10 項註冊，其中 10 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | bevacizumab | 10 |
| 註冊證持有商 | ROCHE HONG KONG LIMITED | 4 |
| 註冊證持有商 | AMGEN HONG KONG LIMITED | 2 |
| 註冊證持有商 | CELLTRION HEALTHCARE HONG KONG LIMITED | 2 |
| 註冊證持有商 | PRIMEDICA LIMITED | 2 |
| 製劑類別 | 單一成分 | 10 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 10 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-bevacizumab-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（抗 VEGF 單株抗體），非傳統細胞毒性藥物 |
| 骨髓抑制風險 | 低（單用時非主要風險；與化療併用時需依併用藥物評估） |
| 致吐性分級 | 低 |
| 監測項目 | 請參考原廠仿單的警語與注意事項 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

## 安全性考量

- **藥物交互作用**：本報告彙整資料顯示共 22 筆交互作用紀錄，其中屬於 Major 等級的有：
  - Deferiprone
  - Samarium (153Sm) lexidronam
  - Panitumumab
  - Sunitinib
  - Thalidomide
- 其餘多為 Moderate 等級，包括雙磷酸鹽類（如 Alendronic acid、Risedronic acid、Ibandronate、Pamidronic acid）、造血生長因子（如 Filgrastim、Pegfilgrastim、Sargramostim）、Palifermin、Idelalisib、Romosozumab 等。

主要警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
會厭腫瘤的預測僅來自模型，沒有任何直接相關的臨床試驗或文獻，證據等級為 L5。作用機轉的推論合理，但不足以支持推進。

**若要推進需要：**
- 取得 Bevacizumab 詳細的作用機轉資料
- 針對會厭腫瘤（或相近頭頸部腫瘤）的文獻回顧與臨床前資料
- 取得香港原廠仿單的警語與禁忌症資訊
- 確認給藥途徑與劑型是否適用於此部位的腫瘤
- 評估是否有可行的臨床試驗設計

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Vegzelma (bevacizumab-adcd) prescribing information, CELLTRION USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4cdcccda-7b9a-49d0-ac50-f4605a3c0ebe) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 10 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 12 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

