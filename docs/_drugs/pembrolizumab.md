---
layout: default
title: Pembrolizumab
parent: 僅模型預測 (L5)
nav_order: 673
evidence_level: L5
indication_count: 9
monitor_inn: "PEMBROLIZUMAB"
predicted_indications: ["fibromatosis, gingival", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "hamartoma of lung", "fibroma of lung", "lung benign neoplasm", "ovarioleukodystrophy", "pulmonary sulcus neoplasm", "lung germ cell tumor", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome"]
last_modified_at: 2026-11-24
description: "Pembrolizumab：預測新適應症為牙齦纖維瘤病 (Gingival Fibromatosis)（證據等級 L5）。原適應症：知識圖譜記錄的關聯：非小細胞肺癌、肺癌、轉移性黑色素瘤"
---

# Pembrolizumab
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

## Pembrolizumab：從非小細胞肺癌與轉移性黑色素瘤到牙齦纖維瘤病
{: .text-alpha }

## 一句話總結

Pembrolizumab 是一種 PD-1 免疫檢查點抑制劑（單株抗體），知識圖譜中記錄的原用途為非小細胞肺癌、肺癌與轉移性黑色素瘤。
TxGNN 模型預測它可能對**牙齦纖維瘤病 (Gingival Fibromatosis)** 有效，但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅屬模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜記錄的關聯：非小細胞肺癌、肺癌、轉移性黑色素瘤（香港許可證資料未載明適應症文字） |
| 預測新適應症 | 牙齦纖維瘤病 (Gingival Fibromatosis) |
| TxGNN 預測分數 | 0.9940 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

目前此預測的合理性**很有限**。Pembrolizumab 的標靶為 PD-1（PDCD1/CD279），透過阻斷 PD-1 與其配體的結合，解除 T 細胞受抑制的狀態，使免疫系統攻擊腫瘤。根據美國 FDA 核准的 Pembrolizumab 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「PD-1配體PD-L1及PD-L2與T細胞上的PD-1受體結合後，會抑制T細胞增生及細胞激素生成。部分腫瘤會出現PD-1配體上調，經由此路徑的訊號傳遞可能促成腫瘤之主動T細胞免疫監測受到抑制。[…] Pembrolizumab是一種單株抗體，可與PD-1受體結合並阻斷其與PD-L1及PD-L2的交互作用，從而解除PD-1路徑所介導的免疫反應抑制，包括抗腫瘤免疫反應。」英文原文："Binding of the PD-1 ligands, PD-L1 and PD-L2, to the PD-1 receptor found on T cells, inhibits T cell proliferation and cytokine production. Upregulation of PD-1 ligands occurs in some tumors and signaling through this pathway can contribute to inhibition of active T-cell immune surveillance of tumors. […] Pembrolizumab is a monoclonal antibody that binds to the PD-1 receptor and blocks its interaction with PD-L1 and PD-L2, releasing PD-1 pathway-mediated inhibition of the immune response, including the anti-tumor immune response."（[DailyMed: Keytruda (pembrolizumab) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9333c79b-d487-4538-a9f0-71b91a02b287)，版本日期 2026-10-16；查閱日期 2026-11-19）。

牙齦纖維瘤病是一種遺傳性或藥物誘發的纖維化病變，目前沒有已知的 PD-1 路徑參與。因此，我們未能找到可連結 pembrolizumab 與此疾病的機轉。高分預測來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

<!-- review:begin hk-lt-20261225-pembrolizumab-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Pembrolizumab 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT03486873](https://clinicaltrials.gov/study/NCT03486873) | Long-term Safety and Efficacy Extension Study for Participants With Advanced Tumors Who Are Currently on Treatment or in Follow-up in a Pembrolizumab… | Phase 3 | Recruiting | 3500 | Queen Mary Hospital ( Site 1902) · Queen Mary Hospital-Department of Medicine (Respiratory) ( Site 1900) · Princess Margaret Hospital ( Site 1903) | 2018-08-21 – 2043-08-04 |
| [NCT06966700](https://clinicaltrials.gov/study/NCT06966700) | A Clinical Study of Sacituzumab Tirumotecan (Sac-TMT, MK-2870) in People With Breast Cancer (MK-2870-032) | Phase 3 | Recruiting | 2400 | Hong Kong United Oncology Centre ( Site 1304) · Queen Mary Hospital ( Site 1300) · Prince of Wales Hospital ( Site 1301)，另有 1 間 | 2025-06-30 – 2034-12-29 |
| [NCT06112379](https://clinicaltrials.gov/study/NCT06112379) | A Phase III Randomised Study to Evaluate Dato-DXd and Durvalumab for Neoadjuvant/Adjuvant Treatment of Triple-Negative or Hormone Receptor-low/HER2-ne… | Phase 3 | Active Not Recruiting | 1902 | Research Site | 2023-11-14 – 2032-09-23 |
| [NCT03675737](https://clinicaltrials.gov/study/NCT03675737) | Pembrolizumab (MK-3475) Plus Chemotherapy Versus Placebo Plus Chemotherapy in Participants Gastric or Gastroesophageal Junction (GEJ) Adenocarcinoma (… | Phase 3 | Completed | 1579 | Prince of Wales Hospital ( Site 2503) · Princess Margaret Hospital. ( Site 2502) · Queen Mary Hospital ( Site 2501) | 2018-11-08 – 2025-03-03 |
| [NCT06393374](https://clinicaltrials.gov/study/NCT06393374) | Sacituzumab Tirumotecan (MK-2870) Plus Pembrolizumab Versus TPC in TNBC Who Did Not Achieve pCR (MK-2870-012) | Phase 3 | Recruiting | 1530 | Queen Mary Hospital ( Site 3600) · Hong Kong United Oncology Centre ( Site 3601) · Prince of Wales Hospital ( Site 3602) | 2024-06-24 – 2037-12-14 |
| [NCT06312176](https://clinicaltrials.gov/study/NCT06312176) | A Study of Sacituzumab Tirumotecan (MK-2870) as a Single Agent and in Combination With Pembrolizumab (MK-3475) Versus Treatment of Physician's Choice… | Phase 3 | Active Not Recruiting | 1320 | Queen Mary Hospital ( Site 2040) · Prince of Wales Hospital ( Site 2041) | 2024-04-14 – 2032-06-11 |
| [NCT04738487](https://clinicaltrials.gov/study/NCT04738487) | Coformulation of Pembrolizumab/Vibostolimab (MK-7684A) Versus Pembrolizumab (MK-3475) Monotherapy for Programmed Cell Death 1 Ligand 1 (PD-L1) Positiv… | Phase 3 | Terminated | 1264 | Hong Kong Integrated Oncology Centre ( Site 1301) · Queen Mary Hospital ( Site 1303) · Hong Kong United Oncology Centre ( Site 1302)，另有 1 間 | 2021-04-07 – 2026-01-27 |
| [NCT05555732](https://clinicaltrials.gov/study/NCT05555732) | Datopotamab Deruxtecan (Dato-DXd) and Pembrolizumab With or Without Platinum Chemotherapy in 1L Non-Small Cell Lung Cancer (TROPION-Lung07) | Phase 3 | Active Not Recruiting | 1233 | Tuen Mun Hospital · Prince of Wales Hospital / The Chinese University of Hong Kong · Queen Mary Hospital | 2023-01-11 – 2031-05-11 |
| [NCT04003636](https://clinicaltrials.gov/study/NCT04003636) | Pembrolizumab (MK-3475) Plus Gemcitabine/Cisplatin Versus Placebo Plus Gemcitabine/Cisplatin for First-Line Advanced and/or Unresectable Biliary Tract… | Phase 3 | Completed | 1069 | Pamela Youde Nethersole Eastern Hospital ( Site 0857) · Prince of Wales Hospital ( Site 0855) · Princess Margaret Hospital. ( Site 0856)，另有 2 間 | 2019-09-24 – 2025-04-01 |
| [NCT05502237](https://clinicaltrials.gov/study/NCT05502237) | Zimberelimab and Domvanalimab in Combination With Chemotherapy Versus Pembrolizumab With Chemotherapy in Patients With Untreated Metastatic Non-Small… | Phase 3 | Active Not Recruiting | 1021 | Queen Elizabeth Hospital · Queen Mary Hospital · Prince of Wales Hospital | 2022-10-12 – 2029-01 |
| [NCT03768063](https://clinicaltrials.gov/study/NCT03768063) | A Study in Patients Previously Enrolled in a Genentech and/or F. Hoffmann-La Roche Ltd Sponsored Atezolizumab Study | Phase 3 | Active Not Recruiting | 1000 | Queen Mary Hospital | 2019-02-28 – 2028-07-05 |
| [NCT06841354](https://clinicaltrials.gov/study/NCT06841354) | A Study of Sacituzumab Tirumotecan (Sac-TMT, MK-2870) as Monotherapy and in Combination With Pembrolizumab (MK-3475) in Participants With Triple-Negat… | Phase 3 | Recruiting | 1000 | Queen Mary Hospital ( Site 6000) · Prince of Wales Hospital ( Site 6001) | 2025-03-16 – 2030-05-18 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 70 項，表中列出 12 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-pembrolizumab-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-64228 | KEYTRUDA SOLUTION FOR INJECTION 100MG/4ML | 單一成分 | MERCK SHARP & DOHME (ASIA) LTD | 有效 |

<!-- licenses:end -->

此為單一成分許可證，廠商為 MERCK SHARP & DOHME (ASIA) LTD。

---

<!-- review:begin hk-lf-20261225-pembrolizumab-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Pembrolizumab 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | pembrolizumab | 1 |
| 註冊證持有商 | MERCK SHARP & DOHME (ASIA) LTD | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-pembrolizumab-1 -->

## 細胞毒性

Pembrolizumab 為抗腫瘤的免疫治療藥物，屬免疫檢查點抑制劑，並非傳統細胞毒性化療藥物。

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 免疫治療（PD-1 抑制劑） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單的警語與注意事項 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

---

## 安全性考量

- **藥物交互作用**：共查得 13 筆。
  - 重大等級（Major）：lenalidomide、pomalidomide、thalidomide。
  - 中度等級（Moderate）：多種皮質類固醇，包括 hydrocortisone、triamcinolone、dexamethasone、betamethasone、budesonide、prednisolone、prednisone、methylprednisolone、deflazacort。

其他警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測僅來自模型分數，沒有任何臨床試驗或文獻直接研究 pembrolizumab 用於牙齦纖維瘤病，也找不到合理的機轉連結，證據等級為 L5。
- 目前缺乏仿單層級的警語與禁忌症資料，無法進行安全性篩選。

**若要推進需要：**
- 取得 pembrolizumab 的作用機轉資料，並評估 PD-1 路徑與牙齦纖維化的任何關聯。
- 進行前臨床或機轉研究，建立生物學上的合理依據。
- 取得香港衛生署的仿單，補齊警語與禁忌症資料。
- 評估免疫相關不良反應對此族群的風險與效益。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Keytruda (pembrolizumab) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9333c79b-d487-4538-a9f0-71b91a02b287) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 12 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

