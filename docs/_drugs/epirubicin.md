---
layout: default
title: Epirubicin
parent: 僅模型預測 (L5)
nav_order: 328
drugbank_id: DB00445
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "Epirubicin"
predicted_indications: ["primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "small cell lung carcinoma", "pulmonary blastoma", "lung mixed small cell and squamous cell carcinoma", "myeloid leukemia", "upper aerodigestive tract neoplasm"]
description: "Epirubicin：預測新適應症為原發性肺淋巴瘤 (primary pulmonary lymphoma)（證據等級 L5）。香港藥劑製品註冊：10 張（有效 10 張）"
---

# Epirubicin
{: .fs-9 }

證據等級: **L5** | 預測適應症: **7** 個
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

## Epirubicin: 原發性肺淋巴瘤 (primary pulmonary lymphoma)
{: .text-alpha }

## 一句話總結

Epirubicin 是一種蒽環類（anthracycline）細胞毒性抗腫瘤藥物。
TxGNN 模型預測它可能對**原發性肺淋巴瘤 (primary pulmonary lymphoma)** 有效，
但目前**沒有臨床試驗**，也沒有任何研究直接在此疾病中測試 epirubicin，僅有 1 篇一般性綜述與數篇淋巴瘤相關文獻，證據等級為 **L5**。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 原發性肺淋巴瘤 (primary pulmonary lymphoma) |
| TxGNN 預測分數 | 0.9971 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 10 張／共 10 張） |
| 許可證數 | 10 張（有效 10 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Epirubicin 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Epirubicin 為一種蒽環類細胞毒性藥物。雖然已知蒽環類藥物可干擾真核細胞內多種生化及生物功能，但 epirubicin 細胞毒性及／或抗增生特性的確切機轉尚未完全闡明。」英文原文："Epirubicin is an anthracycline cytotoxic agent. Although it is known that anthracyclines can interfere with a number of biochemical and biological functions within eukaryotic cells, the precise mechanisms of epirubicin's cytotoxic and/or antiproliferative properties have not been completely elucidated."（[DailyMed: Ellence (epirubicin hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a03c798-a652-4895-b29c-3b521a89ba42)，版本日期 2026-07-24；查閱日期 2026-11-19）。就藥物類別而言，epirubicin 屬蒽環類抗生素，為 doxorubicin 的 4' 位差向異構物，一般認為其作用方式是抑制拓樸異構酶 II 並嵌入 DNA，干擾 DNA 的合成與功能。

蒽環類藥物是淋巴瘤治療的常見骨幹，epirubicin 也曾出現在 CEOP/CEPP、VEBEP 等淋巴瘤方案中，因此對淋巴組織惡性腫瘤具有細胞毒性在生物學上說得通。

但需要留意：檢索到的文獻多為一般性淋巴瘤（如瀰漫性大 B 細胞淋巴瘤、何杰金氏淋巴瘤）或肺／胸膜淋巴瘤的個案報告，並未針對原發性肺淋巴瘤測試 epirubicin。標準方案以 doxorubicin 為基礎的 R-CHOP 為主，epirubicin 並無明顯優勢。

## 臨床試驗證據

目前無相關臨床試驗登記

## 文獻證據

下列文獻均未直接以 epirubicin 研究原發性肺淋巴瘤：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [7686469](https://pubmed.ncbi.nlm.nih.gov/7686469/) | 1993 | Review | Drugs | 回顧 epirubicin 的藥效學、藥動學與癌症化療用途，療效與 doxorubicin 方案相當（一般性綜述，非肺淋巴瘤專屬） |
| [40728626](https://pubmed.ncbi.nlm.nih.gov/40728626/) | 2025 | Cohort | Annals of Hematology | 回溯性分析 117 位 DLBCL 患者接受 Pola-R-CHP 一線治療的療效與安全性（未使用 epirubicin） |
| [39192408](https://pubmed.ncbi.nlm.nih.gov/39192408/) | 2024 | Cohort | Zhongguo Shi Yan Xue Ye Xue Za Zhi | 利妥昔單抗時代原發性結外 DLBCL 的臨床特徵與預後因子 |
| [1866500](https://pubmed.ncbi.nlm.nih.gov/1866500/) | 1991 | Review | Rev Invest Clin | 報告 1 例肺部非何杰金氏淋巴瘤 |
| [36237246](https://pubmed.ncbi.nlm.nih.gov/36237246/) | 2022 | Case report | Translational Cancer Research | 中國首例胸膜 MALT 淋巴瘤個案，並討論誤診問題 |
| [10526668](https://pubmed.ncbi.nlm.nih.gov/10526668/) | 1999 | Cohort | Cancer Journal | VEBEP 方案加受累野放療用於晚期何杰金氏病的先導研究 |

<!-- review:begin hk-lt-20261225-epirubicin-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Epirubicin 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01358877](https://clinicaltrials.gov/study/NCT01358877) | A Study of Pertuzumab in Addition to Chemotherapy and Trastuzumab as Adjuvant Therapy in Participants With Human Epidermal Growth Receptor 2 (HER2)-Po… | Phase 3 | Completed | 4804 | Queen Mary Hospital; Dept. of Clinical Oncology · Queen Mary Hospital; Surgery | 2011-11-08 – 2024-11-28 |
| [NCT00625898](https://clinicaltrials.gov/study/NCT00625898) | BETH Study: Treatment of HER2 Positive Breast Cancer With Chemotherapy Plus Trastuzumab vs Chemotherapy Plus Trastuzumab Plus Bevacizumab | Phase 3 | Terminated | 3509 | Prince of Wales Hospital · Queen Elizabeth Hospital | 2008-04 – 2014-07 |
| [NCT06966700](https://clinicaltrials.gov/study/NCT06966700) | A Clinical Study of Sacituzumab Tirumotecan (Sac-TMT, MK-2870) in People With Breast Cancer (MK-2870-032) | Phase 3 | Recruiting | 2400 | Hong Kong United Oncology Centre ( Site 1304) · Queen Mary Hospital ( Site 1300) · Prince of Wales Hospital ( Site 1301)，另有 1 間 | 2025-06-30 – 2034-12-29 |
| [NCT03498716](https://clinicaltrials.gov/study/NCT03498716) | A Study Comparing Atezolizumab (Anti PD-L1 Antibody) In Combination With Adjuvant Anthracycline/Taxane-Based Chemotherapy Versus Chemotherapy Alone In… | Phase 3 | Terminated | 2199 | Queen Mary Hospital · Pamela Youde Nethersole Eastern Hospital; Clinical Oncology · Queen Elizabeth Hospital Department of Clinical Oncology | 2018-08-02 – 2023-08-14 |
| [NCT06112379](https://clinicaltrials.gov/study/NCT06112379) | A Phase III Randomised Study to Evaluate Dato-DXd and Durvalumab for Neoadjuvant/Adjuvant Treatment of Triple-Negative or Hormone Receptor-low/HER2-ne… | Phase 3 | Active Not Recruiting | 1902 | Research Site | 2023-11-14 – 2032-09-23 |
| [NCT01966471](https://clinicaltrials.gov/study/NCT01966471) | A Study of Trastuzumab Emtansine (Kadcyla) Plus Pertuzumab (Perjeta) Following Anthracyclines in Comparison With Trastuzumab (Herceptin) Plus Pertuzum… | Phase 3 | Completed | 1846 | Princess Margaret Hospital; Oncology · Tuen Mun Hospital; Clinical Oncology · Queen Mary Hospital; Dept of Surgery | 2014-01-31 – 2021-06-04 |
| [NCT00950300](https://clinicaltrials.gov/study/NCT00950300) | A Study to Compare Subcutaneous (SC) Versus Intravenous (IV) Administration of Herceptin (Trastuzumab) in Women With Human Epidermal Growth Factor Rec… | Phase 3 | Completed | 596 | Queen Mary Hospital; Surgery | 2009-10-16 – 2017-01-24 |
| [NCT03286634](https://clinicaltrials.gov/study/NCT03286634) | ASIA Down Syndrome Acute Lymphoblastic Leukemia 2016 | Phase 2 | Active Not Recruiting | 60 | Prince of Wales Hospital | 2017-04-18 – 2033-03-31 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 8 項，表中列出 8 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-epirubicin-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-44164 | PHARMORUBICIN CS INJ 2MG/ML | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-50380 | EPIRUBICIN EBEWE INJ 2MG/ML | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-61697 | CIAZIL SOLUTION FOR INJECTION 10MG/5ML | 單一成分 | LSB (HK) LIMITED | 有效 |
| HK-66403 | ANTHRACIN SOLUTION FOR INJECTION 50MG/25ML | 單一成分 | FRESENIUS KABI HONG KONG LIMITED | 有效 |
| HK-65836 | ACCORD EPIRUBICIN HYDROCHLORIDE SOLUTION FOR INJECTION OR INFUSION 200MG/100ML | 單一成分 | JACOBSON MARKETING LIMITED | 有效 |

上表列出其中 5 張（共 10 張）。

<!-- licenses:end -->

許可證狀態與市場狀態見本頁快速總覽與上表。上表僅列出 5 張主要許可證。

<!-- review:begin hk-lic-20261201s-epirubicin-1 -->

> **查核更正（2026-12-01）**：原文為「目前 10 張許可證皆為有效狀態，市場狀態為已上市。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-epirubicin-1 -->

<!-- review:begin hk-lf-20261225-epirubicin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Epirubicin 在資料中有 10 項註冊，其中 10 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | epirubicin hydrochloride | 10 |
| 註冊證持有商 | JACOBSON MARKETING LIMITED | 4 |
| 註冊證持有商 | FRESENIUS KABI HONG KONG LIMITED | 2 |
| 註冊證持有商 | LSB (HK) LIMITED | 2 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 1 |
| 註冊證持有商 | SANDOZ HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 10 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 10 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-epirubicin-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（蒽環類，拓樸異構酶 II 抑制劑／DNA 嵌入劑） |
| 骨髓抑制風險 | 高（相關禁忌資料涉及嗜中性白血球減少、血小板減少、顆粒球缺乏） |
| 致吐性分級 | 中至高（依藥物類別判斷） |
| 監測項目 | CBC（含分類）、肝腎功能、心臟功能（如心臟超音波／LVEF） |
| 處置防護 | 需依細胞毒性藥物處置規範操作 |

詳細警語請參考原廠仿單。

## 安全性考量

- **藥物交互作用**：已查詢到 100 筆交互作用，其中較重要的 Major 等級包括 cimetidine、dolasetron；Moderate 等級包括 clarithromycin、levofloxacin、bupropion、loperamide、famotidine 等。
- **需審慎評估的狀況**：資料顯示下列疾病與 epirubicin 有禁忌關聯：肝衰竭或肝病、腎臟疾病、血小板減少、嗜中性白血球減少、顆粒球缺乏、心肌梗塞、心肌病變、心臟傳導疾病、口腔黏膜炎等。此為關聯性資料，並非仿單原文。
- 蒽環類另有心毒性與治療相關續發性白血病（AML/MDS）的風險，文獻中亦有相關報告。

其餘安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗或研究直接在原發性肺淋巴瘤中測試 epirubicin，證據等級僅為 L5，僅有模型預測分數（0.9971）支持。
- 標準的蒽環類骨幹是 doxorubicin 為基礎的 R-CHOP，epirubicin 並無明確優勢，且其心毒性與骨髓抑制風險不容忽視。

**若要推進需要：**
- 針對原發性肺淋巴瘤的 epirubicin 臨床前或回溯性研究，並與 doxorubicin 比較
- 取得香港仿單的警語與禁忌資料，完成安全性篩查
- 補充詳細的作用機轉資料
- 評估心臟毒性與累積劑量的監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Ellence (epirubicin hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a03c798-a652-4895-b29c-3b521a89ba42) |
| 2026-12-01 | 「10 張皆有效、已上市」→ 指向快速總覽與表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 10 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 8 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

