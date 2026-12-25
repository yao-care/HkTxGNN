---
layout: default
title: Atezolizumab
parent: 僅模型預測 (L5)
nav_order: 79
evidence_level: L5
indication_count: 6
monitor_inn: "Atezolizumab"
predicted_indications: ["uterine ligament adenocarcinoma", "endocervical carcinoma", "adenoid cystic carcinoma of the cervix uteri", "uterine ligament serous adenocarcinoma", "signet ring cell variant cervical mucinous adenocarcinoma", "intestinal variant cervical mucinous adenocarcinoma"]
last_modified_at: 2026-11-24
description: "Atezolizumab：預測新適應症為子宮韌帶腺癌 (uterine ligament adenocarcinoma)（證據等級 L5）。香港藥劑製品註冊：4 張（有效 4 張）"
---

# Atezolizumab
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

## Atezolizumab：PD-L1 免疫檢查點抑制劑 → 子宮韌帶腺癌 (uterine ligament adenocarcinoma)
{: .text-alpha }

## 一句話總結

Atezolizumab 是一種單株抗體藥物，屬於 PD-L1 免疫檢查點抑制劑類別。
TxGNN 模型預測它可能對**子宮韌帶腺癌 (uterine ligament adenocarcinoma)** 有效，
但目前**沒有任何臨床試驗或文獻**直接支持這個預測，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 子宮韌帶腺癌 (uterine ligament adenocarcinoma) |
| TxGNN 預測分數 | 0.9993 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效 4 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Atezolizumab 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「PD-L1可表達於腫瘤細胞及／或腫瘤浸潤免疫細胞上，並可促成腫瘤微環境中抗腫瘤免疫反應的抑制。PD-L1與T細胞及抗原呈現細胞上的PD-1及B7.1受體結合，會抑制細胞毒性T細胞活性、T細胞增殖及細胞激素產生。[…] Atezolizumab是一種單株抗體，可與PD-L1結合，並阻斷其與PD-1及B7.1受體兩者的交互作用。」英文原文："PD L1 may be expressed on tumor cells and/or tumor infiltrating immune cells and can contribute to the inhibition of the anti-tumor immune response in the tumor microenvironment. Binding of PD L1 to the PD 1 and B7.1 receptors found on T cells and antigen presenting cells suppresses cytotoxic T-cell activity, T-cell proliferation and cytokine production. […] Atezolizumab is a monoclonal antibody that binds to PD L1 and blocks its interactions with both PD 1 and B7.1 receptors."（[DailyMed: Tecentriq (atezolizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fa682c9-a312-4932-9831-f286908660ee)，版本日期 2026-10-13；查閱日期 2026-11-19）。根據藥物類別，Atezolizumab 為抗 PD-L1 抗體，推測其作用在於阻斷 PD-L1 與受體的結合，恢復 T 細胞對腫瘤的活性。

婦科腺癌可能表現 PD-L1，因此從機轉上推測，PD-L1 阻斷有可能適用於子宮韌帶腺癌。但這只是未經驗證的推論，且無法與原始機轉資料核對。

需要強調的是，針對此疾病本身，目前沒有任何臨床試驗或文獻。TxGNN 分數是模型輸出，不能視為療效證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin hk-lt-20261225-atezolizumab-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Atezolizumab 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT03498716](https://clinicaltrials.gov/study/NCT03498716) | A Study Comparing Atezolizumab (Anti PD-L1 Antibody) In Combination With Adjuvant Anthracycline/Taxane-Based Chemotherapy Versus Chemotherapy Alone In… | Phase 3 | Terminated | 2199 | Queen Mary Hospital · Pamela Youde Nethersole Eastern Hospital; Clinical Oncology · Queen Elizabeth Hospital Department of Clinical Oncology | 2018-08-02 – 2023-08-14 |
| [NCT02486718](https://clinicaltrials.gov/study/NCT02486718) | Study to Assess Safety and Efficacy of Atezolizumab (MPDL3280A) Compared to Best Supportive Care Following Chemotherapy in Patients With Lung Cancer [… | Phase 3 | Completed | 1280 | Prince of Wales Hosp | 2015-10-31 – 2026-08-26 |
| [NCT06921785](https://clinicaltrials.gov/study/NCT06921785) | Phase III Study of Rilvegostomig in Combination With Bevacizumab With or Without Tremelimumab as First-line Treatment of Hepatocellular Carcinoma | Phase 3 | Recruiting | 1220 | Research Site | 2025-05-06 – 2030-09-30 |
| [NCT02807636](https://clinicaltrials.gov/study/NCT02807636) | Study of Atezolizumab as Monotherapy and in Combination With Platinum-Based Chemotherapy in Participants With Untreated Locally Advanced or Metastatic… | Phase 3 | Completed | 1213 | Princess Margaret Hospital · Queen Elizabeth Hospital · Queen Mary Hospital，另有 1 間 | 2016-06-30 – 2024-02-12 |
| [NCT04873362](https://clinicaltrials.gov/study/NCT04873362) | A Study Evaluating the Efficacy and Safety of Adjuvant Atezolizumab or Placebo and Trastuzumab Emtansine for Participants With HER2-Positive Breast Ca… | Phase 3 | Active Not Recruiting | 1188 | Queen Mary Hospital · Pamela Youde Nethersole Eastern Hospital · Tuen Mun Hospital | 2021-05-04 – 2034-10-02 |
| [NCT03178552](https://clinicaltrials.gov/study/NCT03178552) | A Study to Evaluate the Efficacy and Safety of Multiple Targeted Therapies as Treatments for Participants With Non-Small Cell Lung Cancer (NSCLC) | Phase 2/3 | Active Not Recruiting | 1000 | Queen Mary Hospital · Prince of Wales Hosp | 2017-09-22 – 2027-06-30 |
| [NCT03768063](https://clinicaltrials.gov/study/NCT03768063) | A Study in Patients Previously Enrolled in a Genentech and/or F. Hoffmann-La Roche Ltd Sponsored Atezolizumab Study | Phase 3 | Active Not Recruiting | 1000 | Queen Mary Hospital | 2019-02-28 – 2028-07-05 |
| [NCT02425891](https://clinicaltrials.gov/study/NCT02425891) | A Study of Atezolizumab in Combination With Nab-Paclitaxel Compared With Placebo With Nab-Paclitaxel for Participants With Previously Untreated Metast… | Phase 3 | Completed | 902 | Queen Mary Hospital; Dept of Medicine | 2015-06-23 – 2021-08-31 |
| [NCT05425940](https://clinicaltrials.gov/study/NCT05425940) | Study of XL092 + Atezolizumab vs Regorafenib in Participants With Metastatic Colorectal Cancer | Phase 3 | Active Not Recruiting | 901 | Exelixis Clinical Site #25 · Exelixis Clinical Site #33 | 2022-09-07 – 2027-01-31 |
| [NCT03755791](https://clinicaltrials.gov/study/NCT03755791) | Study of Cabozantinib in Combination With Atezolizumab Versus Sorafenib in Participants With Advanced Hepatocellular Carcinoma (HCC) Who Have Not Rece… | Phase 3 | Active Not Recruiting | 837 | Exelixis Clinical Site #146 · Exelixis Clinical Site #42 · Exelixis Clinical Site #9 | 2018-06-10 – 2026-07-31 |
| [NCT04513925](https://clinicaltrials.gov/study/NCT04513925) | A Study of Atezolizumab and Tiragolumab Compared With Durvalumab in Participants With Locally Advanced, Unresectable Stage III Non-Small Cell Lung Can… | Phase 3 | Completed | 829 | Princess Margaret Hospital, Oncology · Queen Elizabeth Hospital · Pamela Youde Nethersole Eastern Hospital，另有 2 間 | 2020-08-24 – 2025-07-31 |
| [NCT04660344](https://clinicaltrials.gov/study/NCT04660344) | A Study of Atezolizumab Versus Placebo as Adjuvant Therapy in Participants With High-risk Muscle-invasive Bladder Cancer (MIBC) Who Are ctDNA Positive… | Phase 3 | Completed | 761 | Queen Mary Hospital | 2021-05-03 – 2026-10-01 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 31 項，表中列出 12 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-atezolizumab-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66613 | TECENTRIQ CONCENTRATE FOR SOLUTION FOR INFUSION 840MG/14ML | 單一成分 | ROCHE HONG KONG LIMITED | 有效 |
| HK-66341 | TECENTRIQ CONCENTRATE FOR SOLUTION FOR INFUSION 1200MG/20ML | 單一成分 | ROCHE HONG KONG LIMITED | 有效 |
| HK-65567 | TECENTRIQ CONCENTRATE FOR SOLUTION FOR INFUSION 1200MG/20ML | 單一成分 | ROCHE HONG KONG LIMITED | 有效 |

上表列出其中 3 張（共 4 張）。

<!-- licenses:end -->

上表所列許可證均為單一成分製劑，持證商為 ROCHE HONG KONG LIMITED。

<!-- review:begin hk-lic-20261201s-atezolizumab-1 -->

> **查核更正（2026-12-01）**：原文為「三張許可證均為單一成分製劑，目前皆為有效狀態，持證商為 ROCHE HONG KONG LIMITED。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-atezolizumab-1 -->

<!-- review:begin hk-lf-20261225-atezolizumab-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Atezolizumab 在資料中有 4 項註冊，其中 4 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | atezolizumab | 4 |
| 註冊證持有商 | ROCHE HONG KONG LIMITED | 4 |
| 製劑類別 | 單一成分 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 4 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-atezolizumab-1 -->

## 細胞毒性

Atezolizumab 為免疫治療（PD-L1 抑制劑），並非傳統細胞毒性藥物。請參考原廠仿單的警語與注意事項。

## 安全性考量

- **藥物交互作用**：本次資料共記錄 75 項交互作用，以下為部分代表：
  - 嚴重（Major）：Adalimumab、Baricitinib、卡介苗（BCG，Tice 株活抗原）
  - 中度（Moderate）：多種皮質類固醇（Hydrocortisone、Prednisone、Dexamethasone、Methylprednisolone 等）、Azathioprine、Alemtuzumab、Anakinra、破傷風類毒素疫苗、炭疽疫苗等

整體而言，與免疫抑制劑、皮質類固醇及活性疫苗併用時需特別留意。其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 子宮韌帶腺癌目前沒有任何直接的臨床試驗或文獻，TxGNN 分數 0.9993 僅為模型預測，證據等級為 L5。
- 作用機轉資料與仿單安全性資料皆缺漏，無法進一步評估。

**若要推進需要：**
- 取得詳細的作用機轉資料，確認與此疾病的機轉關聯
- 取得香港衛生署仿單中的警語與禁忌症
- 搜尋並評估子宮韌帶腺癌的相關病例報告、PD-L1 表現資料及早期臨床研究
- 評估此罕見腫瘤是否有可行的臨床試驗設計與病人來源

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Tecentriq (atezolizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fa682c9-a312-4932-9831-f286908660ee) |
| 2026-12-01 | 「三張均單一成分、皆有效」→「上表所列均為單一成分」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 4 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 12 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

