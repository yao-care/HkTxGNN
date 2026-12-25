---
layout: default
title: Trastuzumab Deruxtecan
parent: 僅模型預測 (L5)
nav_order: 897
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Trastuzumab Deruxtecan：預測新適應症為藥物誘發性骨質疏鬆 (Drug-induced Osteoporosis)（證據等級 L5）。原適應症：資料未載明"
monitor_inn: "TRASTUZUMAB DERUXTECAN"
predicted_indications: ["drug-induced osteoporosis"]
---

# Trastuzumab Deruxtecan
{: .fs-9 }

證據等級: **L5** | 預測適應症: **1** 個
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

## Trastuzumab Deruxtecan：從（原適應症資料缺漏）到藥物誘發性骨質疏鬆
{: .text-alpha }

## 一句話總結

Trastuzumab deruxtecan 是一種以 HER2 為標靶的抗體藥物複合體（ADC），在香港以 ENHERTU 品名上市，但本報告編纂的資料中沒有記載其核准適應症。
TxGNN 模型預測它可能對**藥物誘發性骨質疏鬆 (Drug-induced Osteoporosis)** 有效。
目前**沒有臨床試驗與文獻**支持，僅有模型預測分數，證據薄弱。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 資料未載明 |
| 預測新適應症 | 藥物誘發性骨質疏鬆 (Drug-induced Osteoporosis) |
| TxGNN 預測分數 | 0.9931 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Trastuzumab Deruxtecan 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Fam-trastuzumab deruxtecan-nxki 是一種以 HER2 為標靶的抗體藥物複合體。其抗體為人源化抗 HER2 IgG1。小分子 DXd 為一種拓撲異構酶 I 抑制劑，經由可裂解的連接子與抗體相連。」英文原文："Fam-trastuzumab deruxtecan-nxki is a HER2-directed antibody-drug conjugate. The antibody is a humanized anti-HER2 IgG1. The small molecule, DXd, is a topoisomerase I inhibitor attached to the antibody by a cleavable linker."（[DailyMed: Enhertu (fam-trastuzumab deruxtecan-nxki) prescribing information, Daiichi Sankyo Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7e67e73e-ddf4-4e4d-8b50-09d7514910b6)，版本日期 2026-05-15；查閱日期 2026-11-19）。就一般藥理知識而言，trastuzumab deruxtecan 是 HER2 標靶抗體藥物複合體，其酬載 deruxtecan 為拓樸異構酶 I 抑制劑（camptothecin 衍生物）。這段說明來自一般藥理學推論，並非本次編纂資料所提供。

HER2 標靶的細胞毒性藥物傳遞，與藥物誘發性骨質疏鬆之間，並沒有已知的生物學關聯。此預測來自 TxGNN 模型（深度學習），可能反映模型在相關疾病之間學到的相似性（例如與會造成骨質流失的腫瘤相關藥物，如芳香環轉化酶抑制劑、糖皮質素，有共同關聯），而非生物學證據，也不代表真正的治療標的。

細胞毒性化療與癌症治療相關的骨質流失之間，若有關聯，反而暗示潛在的傷害訊號，而非益處。因此，高預測分數不應被視為有效性的證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

<!-- review:begin hk-lt-20261225-trastuzumab_deruxtecan-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Trastuzumab Deruxtecan 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT07060807](https://clinicaltrials.gov/study/NCT07060807) | A Clinical Study of Patritumab Deruxtecan to Treat Breast Cancer (MK-1022-016) | Phase 3 | Recruiting | 1000 | Prince of Wales Hospital ( Site 3301) · Princess Margaret Hospital. ( Site 3302) · Queen Mary Hospital ( Site 3300)，另有 1 間 | 2025-07-21 – 2033-07-14 |
| [NCT06764875](https://clinicaltrials.gov/study/NCT06764875) | A Phase Ⅲ Study of Rilvegostomig in Combination With Fluoropyrimidine and Trastuzumab Deruxtecan as the First-line Treatment for HER2-positive Gastric… | Phase 3 | Recruiting | 840 | Research Site | 2025-03-01 – 2030-12-09 |
| [NCT06899126](https://clinicaltrials.gov/study/NCT06899126) | Study of Trastuzumab Deruxtecan, Pembrolizumab, and Platinum-based Chemotherapy in First-line HER2 Overexpressing Non-small Cell Lung Cancer | Phase 3 | Recruiting | 686 | Queen Elizabeth Hospital · The University of Hong Kong · The Chinese University of Hong Kong，另有 1 間 | 2025-10-24 – 2032-11-24 |
| [NCT06467357](https://clinicaltrials.gov/study/NCT06467357) | Phase 3 Study of T-DXd and Rilvegostomig Versus SoC in Advanced HER2-expressing Biliary Tract Cancer | Phase 3 | Recruiting | 620 | Research Site | 2024-08-12 – 2029-05-16 |
| [NCT03529110](https://clinicaltrials.gov/study/NCT03529110) | DS-8201a Versus T-DM1 for Human Epidermal Growth Factor Receptor 2 (HER2)-Positive, Unresectable and/or Metastatic Breast Cancer Previously Treated Wi… | Phase 3 | Completed | 524 | The Chinese · The University of Hong Kong | 2018-08-09 – 2026-08-31 |
| [NCT04704934](https://clinicaltrials.gov/study/NCT04704934) | Trastuzumab Deruxtecan for Subjects With HER2-Positive Gastric Cancer or Gastro-Esophageal Junction Adenocarcinoma After Progression on or After a Tra… | Phase 3 | Active Not Recruiting | 490 | Pamela Youde Nethersole Eastern Hospital · Princess Margaret Hospital · Queen Mary Hospital，另有 1 間 | 2021-05-21 – 2026-08-31 |
| [NCT05048797](https://clinicaltrials.gov/study/NCT05048797) | A Study to Investigate the Efficacy and Safety of Trastuzumab Deruxtecan as the First Treatment Option for Unresectable, Locally Advanced/Metastatic N… | Phase 3 | Active Not Recruiting | 454 | Research Site | 2021-10-28 – 2027-07-30 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 7 項，表中列出 7 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-trastuzumab_deruxtecan-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-67288 | ENHERTU POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 100MG | 單一成分 | DAIICHI SANKYO HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

廠商為 DAIICHI SANKYO HONG KONG LIMITED，單一成分製劑（狀態見上表）。

<!-- review:begin hk-lic-20261201s-trastuzumab_deruxtecan-1 -->

> **查核更正（2026-12-01）**：原文為「許可證狀態為有效（單一成分）。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-trastuzumab_deruxtecan-1 -->

---

<!-- review:begin hk-lf-20261225-trastuzumab_deruxtecan-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Trastuzumab Deruxtecan 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | trastuzumab deruxtecan | 1 |
| 註冊證持有商 | DAIICHI SANKYO HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-trastuzumab_deruxtecan-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（HER2 抗體藥物複合體，酬載為拓樸異構酶 I 抑制劑） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單的警語與注意事項 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

---

## 安全性考量

- **藥物交互作用**：資料庫共查得 42 筆交互作用，以下列出部分主要項目：
  - **重大 (Major)**：Deferiprone、Samarium (153Sm) lexidronam、Adalimumab、Baricitinib、Certolizumab pegol、Cladribine、Leflunomide、Natalizumab
  - **中度 (Moderate)**：Palifermin、Strontium chloride Sr-89、Roflumilast、Chloramphenicol、Alemtuzumab、Azathioprine、Niraparib 等

主要警語與禁忌症資料缺漏，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 僅有 TxGNN 模型預測分數（0.9931），沒有任何臨床試驗或文獻，證據等級為 L5。
- 機轉上沒有合理的連結，且細胞毒性藥物可能對骨骼健康不利；此預測來自 TxGNN 模型（深度學習），可能反映模型在相關疾病之間學到的相似性，而非生物學證據。

**若要推進需要：**
- 取得香港衛生署仿單，補齊核准適應症、警語與禁忌症
- 補充 DrugBank 作用機轉資料
- 以文獻回顧確認 HER2 標靶 ADC 與骨代謝是否有任何關聯
- 在無機轉與臨床證據前，不建議投入進一步開發資源

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Enhertu (fam-trastuzumab deruxtecan-nxki) prescribing information, Daiichi Sankyo Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7e67e73e-ddf4-4e4d-8b50-09d7514910b6) |
| 2026-12-01 | 「許可證狀態為有效（單一成分）。…」→「單一成分製劑（狀態見上表）。…」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 7 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

