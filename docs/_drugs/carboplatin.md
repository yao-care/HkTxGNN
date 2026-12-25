---
layout: default
title: Carboplatin
parent: 僅模型預測 (L5)
nav_order: 163
evidence_level: L5
indication_count: 9
monitor_inn: "CARBOPLATIN"
predicted_indications: ["rectum mucinous adenocarcinoma", "colon mucinous adenocarcinoma", "adult germ cell tumor", "cervical mucinous adenocarcinoma", "gallbladder mucinous adenocarcinoma", "endometrial mucinous adenocarcinoma", "villoglandular endometrial endometrioid adenocarcinoma", "endometrial mixed adenocarcinoma", "extrahepatic bile duct mucinous adenocarcinoma"]
last_modified_at: 2026-11-24
description: "Carboplatin：預測新適應症為直腸黏液腺癌 (rectum mucinous adenocarcinoma)（證據等級 L5）。香港藥劑製品註冊：10 張（有效 10 張）"
---

# Carboplatin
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

## Carboplatin：鉑類細胞毒性化療藥物 → 直腸黏液腺癌 (rectum mucinous adenocarcinoma)
{: .text-alpha }

## 一句話總結

Carboplatin（卡鉑）是鉑類細胞毒性化療藥物，目前在香港有多張有效許可證。
TxGNN 模型預測它可能對**直腸黏液腺癌 (rectum mucinous adenocarcinoma)** 有效，預測分數為 0.9928。
但本報告整理的資料中**沒有任何直接相關的臨床試驗或文獻**，這個預測目前僅屬模型推論。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 直腸黏液腺癌 (rectum mucinous adenocarcinoma) |
| TxGNN 預測分數 | 0.9928 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 10 張／共 10 張） |
| 許可證數 | 10 張（有效 10 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Carboplatin 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Carboplatin 是一種鉑類藥物，可與 DNA 結合並形成 DNA 交聯。這些交聯會抑制 DNA 複製及轉錄，並引發導致細胞死亡的細胞毒性過程。」英文原文："Carboplatin is a platinum-based drug that binds to DNA and forms DNA cross-links. These crosslinks inhibit DNA replication and transcription and trigger cytotoxic processes that lead to cell death."（[DailyMed: Kyxata (carboplatin) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f91c48da-68d1-4aa7-89b8-d84a3e8b629b)，版本日期 2026-11-09；查閱日期 2026-11-19）。Carboplatin 屬於鉑類化療藥物，一般認為其作用方式是造成 DNA 損傷、抑制腫瘤細胞分裂。這只是藥物類別層面的通則，並非針對直腸黏液腺癌的機轉證據。

這項預測的依據，主要是模型從黏液性腺癌的共同組織型態推得的高分，並非來自直接的臨床或機轉研究。本次查詢沒有找到針對直腸黏液腺癌使用 carboplatin 的試驗或文獻。

因此，這個預測的合理性仍待驗證。黏液性腺癌常被認為對化療反應較差，這一點也需要在後續評估中特別留意。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin hk-lt-20261225-carboplatin-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Carboplatin 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01358877](https://clinicaltrials.gov/study/NCT01358877) | A Study of Pertuzumab in Addition to Chemotherapy and Trastuzumab as Adjuvant Therapy in Participants With Human Epidermal Growth Receptor 2 (HER2)-Po… | Phase 3 | Completed | 4804 | Queen Mary Hospital; Dept. of Clinical Oncology · Queen Mary Hospital; Surgery | 2011-11-08 – 2024-11-28 |
| [NCT00625898](https://clinicaltrials.gov/study/NCT00625898) | BETH Study: Treatment of HER2 Positive Breast Cancer With Chemotherapy Plus Trastuzumab vs Chemotherapy Plus Trastuzumab Plus Bevacizumab | Phase 3 | Terminated | 3509 | Prince of Wales Hospital · Queen Elizabeth Hospital | 2008-04 – 2014-07 |
| [NCT00021255](https://clinicaltrials.gov/study/NCT00021255) | Combination Chemotherapy With or Without Trastuzumab in Treating Women With Breast Cancer | Phase 3 | Completed | 3222 | Sanofi-Aventis Administrative Office | 2001-04 – 2014-12 |
| [NCT06966700](https://clinicaltrials.gov/study/NCT06966700) | A Clinical Study of Sacituzumab Tirumotecan (Sac-TMT, MK-2870) in People With Breast Cancer (MK-2870-032) | Phase 3 | Recruiting | 2400 | Hong Kong United Oncology Centre ( Site 1304) · Queen Mary Hospital ( Site 1300) · Prince of Wales Hospital ( Site 1301)，另有 1 間 | 2025-06-30 – 2034-12-29 |
| [NCT06112379](https://clinicaltrials.gov/study/NCT06112379) | A Phase III Randomised Study to Evaluate Dato-DXd and Durvalumab for Neoadjuvant/Adjuvant Treatment of Triple-Negative or Hormone Receptor-low/HER2-ne… | Phase 3 | Active Not Recruiting | 1902 | Research Site | 2023-11-14 – 2032-09-23 |
| [NCT01450761](https://clinicaltrials.gov/study/NCT01450761) | Trial in Extensive-Disease Small Cell Lung Cancer (ED-SCLC) Subjects Comparing Ipilimumab Plus Etoposide and Platinum Therapy to Etoposide and Platinu… | Phase 3 | Completed | 1351 | Local Institution | 2011-12-13 – 2017-05-17 |
| [NCT00322452](https://clinicaltrials.gov/study/NCT00322452) | First Line IRESSA™ Versus Carboplatin/Paclitaxel in Asia | Phase 3 | Completed | 1329 | Research Site | 2006-03 – 2010-06 |
| [NCT01285609](https://clinicaltrials.gov/study/NCT01285609) | Phase 3 Trial in Squamous Non Small Cell Lung Cancer Subjects Comparing Ipilimumab Versus Placebo in Addition to Paclitaxel and Carboplatin | Phase 3 | Completed | 1289 | Local Institution | 2011-01-16 – 2017-08-22 |
| [NCT00662597](https://clinicaltrials.gov/study/NCT00662597) | ASA404 or Placebo in Combination With Paclitaxel and Carboplatin as First-Line Treatment for Stage IIIb/IV Non-Small Cell Lung Cancer | Phase 3 | Terminated | 1285 | Novartis Investigative Site | 2008-04 – 2010-05 |
| [NCT05555732](https://clinicaltrials.gov/study/NCT05555732) | Datopotamab Deruxtecan (Dato-DXd) and Pembrolizumab With or Without Platinum Chemotherapy in 1L Non-Small Cell Lung Cancer (TROPION-Lung07) | Phase 3 | Active Not Recruiting | 1233 | Tuen Mun Hospital · Prince of Wales Hospital / The Chinese University of Hong Kong · Queen Mary Hospital | 2023-01-11 – 2031-05-11 |
| [NCT02807636](https://clinicaltrials.gov/study/NCT02807636) | Study of Atezolizumab as Monotherapy and in Combination With Platinum-Based Chemotherapy in Participants With Untreated Locally Advanced or Metastatic… | Phase 3 | Completed | 1213 | Princess Margaret Hospital · Queen Elizabeth Hospital · Queen Mary Hospital，另有 1 間 | 2016-06-30 – 2024-02-12 |
| [NCT03164616](https://clinicaltrials.gov/study/NCT03164616) | Study of Durvalumab + Tremelimumab With Chemotherapy or Durvalumab With Chemotherapy or Chemotherapy Alone for Patients With Lung Cancer (POSEIDON). | Phase 3 | Active Not Recruiting | 1186 | Research Site | 2017-06-01 – 2027-11-15 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 72 項，表中列出 12 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-carboplatin-1 -->

## 香港上市資訊

香港含本藥成分的許可證均為單一成分製劑，張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表。以下列出部分主要許可證：

<!-- review:begin hk-lic-20261201s-carboplatin-1 -->

> **查核更正（2026-12-01）**：原文為「香港市場狀態：已上市。所有登記的許可證均為單一成分製劑且仍有效。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-carboplatin-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-35025 | PARAPLATIN INJ 10MG/ML | 單一成分 | DKSH HONG KONG LIMITED | 有效 |
| HK-61610 | CARBOPLATIN CONCENTRATE FOR SOLUTION FOR INFUSION 450MG/45ML | 單一成分 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |
| HK-60146 | KEMOCARB INJ 450MG/45ML | 單一成分 | FRESENIUS KABI HONG KONG LIMITED | 有效 |
| HK-66515 | CARBOPLATIN-TRANET CONCENTRATE FOR SOLUTION FOR INFUSION 450MG/45ML | 單一成分 | THE INTERNATIONAL MEDICAL COMPANY LIMITED | 有效 |
| HK-65993 | CARBOPLATIN MYLAN CONCENTRATE FOR SOLUTION FOR INFUSION 150MG/15ML | 單一成分 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 10 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-carboplatin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Carboplatin 在資料中有 10 項註冊，其中 10 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | carboplatin | 10 |
| 註冊證持有商 | FRESENIUS KABI HONG KONG LIMITED | 2 |
| 註冊證持有商 | THE INTERNATIONAL MEDICAL COMPANY LIMITED | 2 |
| 註冊證持有商 | DKSH HONG KONG LIMITED | 1 |
| 註冊證持有商 | HONG KONG MEDICAL SUPPLIES LTD | 1 |
| 註冊證持有商 | VIATRIS HEALTHCARE HONG KONG LIMITED | 1 |
| 註冊證持有商 | 其餘 3 項 | 3 |
| 製劑類別 | 單一成分 | 10 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 10 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-carboplatin-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（鉑類） |
| 骨髓抑制風險 | 高（為鉑類藥物的主要劑量限制性毒性，常見血小板與嗜中性白血球減少） |
| 致吐性分級 | 中至高（依劑量而異） |
| 監測項目 | CBC（含分類與血小板）、腎功能、肝功能、電解質；留意神經病變與聽力變化 |
| 處置防護 | 需依細胞毒性藥物處置規範操作 |

上述內容依藥物類別的一般認知整理，非取自本次彙整的原廠仿單資料。實際使用請參考原廠仿單的警語與注意事項。

## 安全性考量

- **藥物交互作用**：本次彙整的資料顯示共有 100 筆交互作用紀錄，以下為已列出的主要項目。
  - 中度：質子幫浦抑制劑（rabeprazole、omeprazole、esomeprazole、lansoprazole、dexlansoprazole、pantoprazole）、胺基糖苷類抗生素（kanamycin、neomycin、streptomycin）、vancomycin、metronidazole、tinidazole、rosuvastatin、simvastatin。
  - 輕度：levofloxacin。
- **需謹慎評估的疾病狀態**（未經仿單確認）：腎臟疾病、肝臟疾病、血小板減少、嗜中性白血球減少、貧血、白血球減少、周邊神經病變、凝血異常、聽力障礙。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 這項預測目前只有模型分數支持，沒有任何針對直腸黏液腺癌的臨床試驗或文獻，證據等級為 L5。
- 黏液性腺癌的化療反應可能較差，且缺乏作用機轉資料，現階段不宜推進。

**若要推進需要：**
- 搜尋並確認 carboplatin 用於直腸（或大腸）黏液腺癌的臨床或觀察性研究。
- 補充詳細的作用機轉資料，並評估黏液性組織型態對鉑類藥物的敏感性。
- 取得香港原廠仿單的警語與禁忌症資料，完成安全性評估。
- 與標準治療比較，評估臨床上是否有納入 carboplatin 的需求。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Kyxata (carboplatin) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f91c48da-68d1-4aa7-89b8-d84a3e8b629b) |
| 2026-12-01 | 「已上市、均單一成分且有效」→ 單一成分保留，狀態指向表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 10 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 12 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

