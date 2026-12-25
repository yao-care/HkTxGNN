---
layout: default
title: Remdesivir
parent: 僅模型預測 (L5)
nav_order: 764
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "Remdesivir"
predicted_indications: ["multiple endocrine neoplasia", "HIV infectious disease", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "homozygous familial hypercholesterolemia"]
description: "Remdesivir：預測新適應症為多發性內分泌腫瘤 (multiple endocrine neoplasia)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Remdesivir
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

## Remdesivir: 多發性內分泌腫瘤 (multiple endocrine neoplasia)
{: .text-alpha }

## 一句話總結

Remdesivir 是一種核苷酸類似物前驅藥，為抗病毒藥物，在香港以 VEKLURY 品名上市，但目前整理的資料中沒有記載其核准適應症。
TxGNN 模型預測它可能對**多發性內分泌腫瘤 (Multiple Endocrine Neoplasia)** 有效，分數很高，但**沒有任何臨床試驗或文獻**支持，且機轉上找不到合理關聯，較可能是模型的假象。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 多發性內分泌腫瘤 (multiple endocrine neoplasia) |
| TxGNN 預測分數 | 0.9950 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Remdesivir 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Remdesivir 為一種抗病毒藥物，具有對抗嚴重急性呼吸道症候群冠狀病毒 2 型（SARS-CoV-2）的活性。[…] Remdesivir 為 SARS-CoV-2 RNA 依賴性 RNA 聚合酶（RdRp）的抑制劑，而 RdRp 為病毒複製所必需。Remdesivir 為一種腺苷核苷酸前驅藥，可分布至細胞內，並視細胞類型而經由羧酸酯酶 1 及／或組織蛋白酶 A 代謝為核苷單磷酸中間產物。」英文原文："Remdesivir is an antiviral drug with activity against severe acute respiratory syndrome coronavirus 2 (SARS-CoV-2). […] Remdesivir is an inhibitor of the SARS-CoV-2 RNA-dependent RNA polymerase (RdRp), which is essential for viral replication. Remdesivir is an adenosine nucleotide prodrug that distributes into cells where it is metabolized to a nucleoside monophosphate intermediate by carboxyesterase 1 and/or cathepsin A, depending upon the cell type."（[DailyMed: Veklury (remdesivir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0978fa8-53ff-4ca2-82a7-567fd3e958ca)，版本日期 2026-07-29；查閱日期 2026-11-19）。根據已知資訊，Remdesivir 是核苷酸類似物前驅藥，作用在病毒的 RNA 依賴性 RNA 聚合酶 (RdRp)，抑制病毒 RNA 複製。

多發性內分泌腫瘤是遺傳性腫瘤症候群（例如 MEN1、RET 基因突變），致病原因與病毒無關，Remdesivir 在其中沒有已知的作用標的。因此**目前找不到合理的機轉關聯**。這個高分預測的分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，並非生物學證據，沒有研究佐證，很可能是模型假象。

**其他預測適應症的簡要觀察：**
- **HIV 感染（排名 2，分數 0.9932）**：證據最多，但文獻幾乎都在談 COVID-19，唯一的試驗 (NCT04385719) 是藥物動力學研究，並非 HIV 療效試驗。HIV 使用逆轉錄酶，Remdesivir 沒有已確立的抗 HIV 活性。
- CMV 是 DNA 病毒，直接抗病毒活性在機轉上不太可能。
- 其餘預測（貓免疫缺乏症候群、猴免疫缺乏病毒感染、同型合子家族性高膽固醇血症、變異型心絞痛、痲瘋病、第 2 型抗凝血酶缺乏等）均無臨床證據，也無合理機轉。

---

## 臨床試驗證據

針對首要預測（多發性內分泌腫瘤），目前無相關臨床試驗登記。

---

## 文獻證據

針對首要預測（多發性內分泌腫瘤），目前無相關文獻。

---

<!-- review:begin hk-lt-20261225-remdesivir-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Remdesivir 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT04292899](https://clinicaltrials.gov/study/NCT04292899) | Study to Evaluate the Safety and Antiviral Activity of Remdesivir (GS-5734™) in Participants With Severe Coronavirus Disease (COVID-19) | Phase 3 | Completed | 4891 | Prince of Wales Hospital · Princess Margaret Hospital · Queen Mary Hospital | 2020-03-06 – 2020-06-30 |
| [NCT04292730](https://clinicaltrials.gov/study/NCT04292730) | Study to Evaluate the Safety and Antiviral Activity of Remdesivir (GS-5734™) in Participants With Moderate Coronavirus Disease (COVID-19) Compared to… | Phase 3 | Completed | 1113 | Prince of Wales Hospital · Princess Margaret Hospital · Queen Mary Hospital | 2020-03-15 – 2020-06-26 |
| [NCT04647695](https://clinicaltrials.gov/study/NCT04647695) | IFN-beta 1b and Remdesivir for COVID19 | Phase 2 | Unknown | 100 | Queen Mary Hospital | 2020-11-20 – 2021-09-30 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 3 項，表中列出 3 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-remdesivir-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66766 | VEKLURY POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 100MG | 單一成分 | GILEAD SCIENCES HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

製造商：Gilead Sciences Hong Kong Limited（單一成分，狀態見上表）。

<!-- review:begin hk-lic-20261201s-remdesivir-1 -->

> **查核更正（2026-12-01）**：原文為「（單一成分、有效）。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-remdesivir-1 -->

---

<!-- review:begin hk-lf-20261225-remdesivir-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Remdesivir 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | remdesivir | 1 |
| 註冊證持有商 | GILEAD SCIENCES HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-remdesivir-1 -->

## 安全性考量

- **藥物交互作用**：已查詢到 100 筆交互作用，以下為部分中度（Moderate）等級的藥物：Acarbose、Doxycycline、Pioglitazone、Amphotericin B、Bupropion、Mesalazine、Clarithromycin、Minocycline、Tetracycline、Vancomycin、Levofloxacin、Neomycin 等。

警語與禁忌症資料請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 首要預測沒有任何臨床試驗或文獻，機轉上也無關聯，屬於僅有模型預測的 L5 等級。
- 即使是證據較多的 HIV 與 CMV，現有資料也只顯示 COVID-19 相關研究，並不支持 Remdesivir 對這些疾病有效。

**若要推進需要：**
- 補齊香港仿單中的核准適應症、警語與禁忌症
- 補充詳細的作用機轉（MOA）資料
- 若仍想探索，先做前臨床或體外實驗，驗證是否存在任何合理的生物學連結
- 優先重新審視與病毒感染相關的預測（如 HIV、CMV），並以直接療效研究而非共病或藥動學研究作為依據

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Veklury (remdesivir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0978fa8-53ff-4ca2-82a7-567fd3e958ca) |
| 2026-12-01 | 「（單一成分、有效）。…」→「（單一成分，狀態見上表）。…」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 3 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

