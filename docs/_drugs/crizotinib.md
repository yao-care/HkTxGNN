---
layout: default
title: Crizotinib
parent: 僅模型預測 (L5)
nav_order: 230
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "CRIZOTINIB"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "hamartoma of lung", "lung benign neoplasm", "lung germ cell tumor", "pulmonary sulcus neoplasm", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "junctional epidermolysis bullosa", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome"]
description: "Crizotinib：預測新適應症為遺傳性牙齦纖維瘤病 (fibromatosis, gingival)（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Crizotinib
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

## Crizotinib: 遺傳性牙齦纖維瘤病 (fibromatosis, gingival)
{: .text-alpha }

## 一句話總結

Crizotinib 是一種口服激酶抑制劑，原本用於治療非小細胞肺癌（NSCLC）與肺癌。
TxGNN 模型預測它可能對**遺傳性牙齦纖維瘤病 (Fibromatosis, Gingival)** 有效，但目前**沒有任何臨床試驗或文獻**支持這個預測，僅為模型預測（證據等級 L5）。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 遺傳性牙齦纖維瘤病 (fibromatosis, gingival) |
| TxGNN 預測分數 | 0.9981 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Crizotinib 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Crizotinib 是受體酪胺酸激酶的抑制劑，包括 ALK、肝細胞生長因子受體（HGFR, c-Met）、ROS1（c-ros）及 Recepteur d'Origine Nantais（RON）。易位可能影響 ALK 基因，導致致癌性融合蛋白的表現。」英文原文："Crizotinib is an inhibitor of receptor tyrosine kinases including ALK, Hepatocyte Growth Factor Receptor (HGFR, c-Met), ROS1 (c-ros), and Recepteur d'Origine Nantais (RON). Translocations can affect the ALK gene resulting in the expression of oncogenic fusion proteins."（[DailyMed: Xalkori (crizotinib) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a51b0de-47d6-455e-a94c-d2c737b04ff7)，版本日期 2026-10-29；查閱日期 2026-11-19）。根據已知文獻，Crizotinib 是 ALK、ROS1 與 c-MET 受體酪胺酸激酶的 ATP 競爭性抑制劑，在 ALK 或 ROS1 重排的非小細胞肺癌中療效已被證實。

然而，就現有資料而言，ALK/ROS1/MET 抑制與遺傳性牙齦纖維瘤病之間**沒有任何支持的機轉連結**。TxGNN 分數雖然很高（0.9981），但排名僅為 4427，且沒有試驗或文獻佐證，應視為尚待驗證的假說，不宜過度解讀。

## 其他排名較前的預測（供參考）

為協助判斷，以下列出其他高分預測的證據概況：

| 預測適應症 | TxGNN 分數 | 證據等級 | 說明 |
|-----------|-----------|---------|------|
| 肺纖維瘤 | 0.9975 | L5 | 僅模型預測，無試驗與文獻 |
| 肺錯構瘤 | 0.9975 | L5 | 僅有 1 篇 ALK 陰性炎性肌纖維母細胞瘤個案報告，與錯構瘤不同，屬間接證據 |
| 肺良性腫瘤 | 0.9973 | L4 | 文獻為 ALK 陽性 NSCLC 的 RCT，屬惡性疾病，為疾病標籤對應的假象 |
| 肺溝腫瘤 | 0.9973 | L5 | 僅模型預測；若為 NSCLC 則療效取決於 ALK/ROS1 狀態 |
| 肺生殖細胞腫瘤 | 0.9973 | L3 | 有 2 個籃式試驗，但屬基因型導向而非組織型特異；僅在腫瘤帶有可介入的 ALK/ROS1/MET 變異時才值得探討 |

## 臨床試驗證據

目前無相關臨床試驗登記（針對預測的牙齦纖維瘤病）。

## 文獻證據

目前無相關文獻（針對預測的牙齦纖維瘤病）。

<!-- review:begin hk-lt-20261225-crizotinib-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Crizotinib 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT02075840](https://clinicaltrials.gov/study/NCT02075840) | A Study Comparing Alectinib With Crizotinib in Treatment-Naive Anaplastic Lymphoma Kinase-Positive Advanced Non-Small Cell Lung Cancer Participants | Phase 3 | Completed | 303 | Tuen Mun Hospital · Pamela Youde Nethersole Eastern Hospital · Princess Margaret Hospital，另有 2 間 | 2014-08-19 – 2025-04-28 |
| [NCT03052608](https://clinicaltrials.gov/study/NCT03052608) | A Study Of Lorlatinib Versus Crizotinib In First Line Treatment Of Patients With ALK-Positive NSCLC | Phase 3 | Active Not Recruiting | 296 | The University of Hong Kong, Department of Clinical Oncology · The University of Hong Kong, Department of Medicine · Tuen Mun Hospital | 2017-04-27 – 2028-12-31 |
| [NCT02767804](https://clinicaltrials.gov/study/NCT02767804) | eXalt3: Study Comparing X-396 (Ensartinib) to Crizotinib in ALK Positive Non-Small Cell Lung Cancer (NSCLC) Patients | Phase 3 | Active Not Recruiting | 290 | Prince of Wales Hospital · Queen Elizabeth Hospital · The University of Hong Kong/Queen Mary Hospital | 2016-06 – 2025-12-31 |
| [NCT02737501](https://clinicaltrials.gov/study/NCT02737501) | ALTA-1L Study: A Study of Brigatinib Versus Crizotinib in Anaplastic Lymphoma Kinase Positive (ALK+) Advanced Non-small Cell Lung Cancer (NSCLC) Parti… | Phase 3 | Completed | 275 | Tuen Mun Hospital · Queen Mary Hospital · Queen Elizabeth Hospital | 2016-05-26 – 2021-01-29 |
| [NCT01639001](https://clinicaltrials.gov/study/NCT01639001) | A Study Of Crizotinib Versus Chemotherapy In Previously Untreated ALK Positive East Asian Non-Small Cell Lung Cancer Patients | Phase 3 | Completed | 207 | Pamela Youde Nethersole Eastern Hospital · Queen Mary Hospital · Prince of Wales Hospital | 2012-09-29 – 2020-01-08 |
| [NCT03194893](https://clinicaltrials.gov/study/NCT03194893) | A Rollover Study of Alectinib in Patients With Anaplastic Lymphoma Kinase (ALK)-Positive or Rearranged During Transfection (RET)-Positive Cancer | Phase 3 | Completed | 50 | Queen Mary Hospital · Queen Elizabeth Hospital Department of Clinical Oncology | 2017-07-05 – 2025-09-18 |
| [NCT01970865](https://clinicaltrials.gov/study/NCT01970865) | A Study Of PF-06463922 An ALK/ROS1 Inhibitor In Patients With Advanced Non Small Cell Lung Cancer With Specific Molecular Alterations | Phase 1/2 | Completed | 364 | Department of Clinical Oncology, Prince of Wales Hospital | 2014-01-08 – 2023-05-24 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 7 項，表中列出 7 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-crizotinib-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-61968 | XALKORI CAP 250MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-61969 | XALKORI CAP 200MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證皆為單方，持證商為 Pfizer Corporation Hong Kong Limited。

<!-- review:begin hk-lic-20261201s-crizotinib-1 -->

> **查核更正（2026-12-01）**：原文為「兩張許可證皆為單方、有效，持證商為 Pfizer Corporation Hong Kong Limited。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-crizotinib-1 -->

<!-- review:begin hk-lf-20261225-crizotinib-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Crizotinib 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | crizotinib | 2 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 2 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-crizotinib-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（ALK/ROS1/MET 酪胺酸激酶抑制劑） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 文獻個案顯示可能發生肝毒性（含致命性肝衰竭）與心臟毒性（心搏過緩、QT 延長），建議監測肝功能與心電圖；其餘請參考原廠仿單 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

## 安全性考量

- **藥物交互作用**：已查得 100 筆交互作用，以下為部分代表：
  - **嚴重 (Major)**：Clarithromycin、Cisapride、Dolasetron、Eliglustat、Granisetron
  - **中度 (Moderate)**：Famotidine、Metformin、Loperamide、Bupropion、Aprepitant、Dexamethasone、Budesonide 等
- **文獻中的安全訊號**（個案報告）：致命性肝衰竭、心臟毒性（心搏過緩、QT 延長、病竇症候群）、多形性紅斑、食道炎。

其餘警語與禁忌症資料缺乏，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高，但沒有任何臨床試驗或文獻支持，也找不到合理的機轉連結，僅屬模型預測（L5）。
- 其他高分預測多為已核准 NSCLC 適應症的疾病標籤對應，並非真正的新適應症訊號；唯一值得進一步探討的是肺生殖細胞腫瘤（L3），且僅限帶有可介入基因變異的情況。

**若要推進需要：**
- 補齊作用機轉（MOA）資料，並評估 ALK/ROS1/MET 與牙齦纖維瘤病的生物學關聯
- 取得香港衛生署原廠仿單，補全警語、禁忌症與核准適應症
- 進行前臨床或機轉驗證，確認是否存在合理的標靶
- 若考慮其他預測適應症，需先確認腫瘤的 ALK/ROS1/MET 分子狀態

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Xalkori (crizotinib) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a51b0de-47d6-455e-a94c-d2c737b04ff7) |
| 2026-12-01 | 「兩張皆單方、有效」→「上表所列皆為單方」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 7 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

