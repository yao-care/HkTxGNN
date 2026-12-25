---
layout: default
title: Lapatinib
parent: 僅模型預測 (L5)
nav_order: 510
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Lapatinib：預測新適應症為隆突性皮膚纖維肉瘤 (Dermatofibrosarcoma Protuberans)（證據等級 L5）。原適應症：HER2 陽性乳癌 (HER2 positive breast carcinoma)"
monitor_inn: "LAPATINIB"
predicted_indications: ["dermatofibrosarcoma protuberans"]
---

# Lapatinib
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

## Lapatinib：從 HER2 陽性乳癌到隆突性皮膚纖維肉瘤
{: .text-alpha }

## 一句話總結

Lapatinib 原本用於治療 HER2 陽性乳癌。
TxGNN 模型預測它可能對**隆突性皮膚纖維肉瘤 (Dermatofibrosarcoma Protuberans, DFSP)** 有效，但目前**沒有任何臨床試驗或文獻**支持，僅為模型預測的假說。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | HER2 陽性乳癌 (HER2 positive breast carcinoma) |
| 預測新適應症 | 隆突性皮膚纖維肉瘤 (Dermatofibrosarcoma Protuberans) |
| TxGNN 預測分數 | 0.9930 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效 4 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Lapatinib 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Lapatinib是一種4-anilinoquinazoline激酶抑制劑，可抑制表皮生長因子受體（EGFR [ErbB1]）及人類表皮受體第2型（HER2 [ErbB2]）受體的細胞內酪胺酸激酶區域（估計K i app值分別為3nM及13nM），其解離半衰期大於或等於300分鐘。Lapatinib在體外及多種動物模型中抑制ErbB驅動的腫瘤細胞生長。」英文原文："Lapatinib is a 4-anilinoquinazoline kinase inhibitor of the intracellular tyrosine kinase domains of both Epidermal Growth Factor Receptor (EGFR [ErbB1]) and of Human Epidermal Receptor Type 2 (HER2 [ErbB2]) receptors (estimated K i app values of 3nM and 13nM, respectively) with a dissociation half-life of greater than or equal to 300 minutes. Lapatinib inhibits ErbB-driven tumor cell growth in vitro and in various animal models."（[DailyMed: Tykerb (lapatinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eee37f88-ec6a-4c30-b8aa-e2c71f93088c)，版本日期 2026-01-27；查閱日期 2026-11-19）。Lapatinib 屬於 EGFR/HER2 雙重酪胺酸激酶抑制劑，其在 HER2 陽性乳癌中的療效已被證實。

然而，DFSP 的主要病因是 COL1A1-PDGFB 融合基因，會活化 PDGFRB 訊號，這也是 imatinib 對此病有效的基礎。依現有資料，EGFR/HER2 抑制與 DFSP 之間並沒有直接的機轉關聯。

若要建立關聯，只能推測可能經由下游 RTK/PI3K/MAPK 訊號的交互作用，且需要獨立驗證。因此，這項預測目前只能視為假說。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

<!-- review:begin hk-lt-20261225-lapatinib-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Lapatinib 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00490139](https://clinicaltrials.gov/study/NCT00490139) | ALTTO (Adjuvant Lapatinib And/Or Trastuzumab Treatment Optimisation) Study; BIG 2-06/N063D | Phase 3 | Completed | 8381 | Novartis Investigative Site | 2007-05-16 – 2021-07-01 |
| [NCT00374322](https://clinicaltrials.gov/study/NCT00374322) | Tykerb Evaluation After Chemotherapy (TEACH): Lapatinib Versus Placebo In Women With Early-Stage Breast Cancer | Phase 3 | Completed | 3166 | GSK Investigational Site | 2006-08 – 2013-07 |
| [NCT00829166](https://clinicaltrials.gov/study/NCT00829166) | A Study of Trastuzumab Emtansine Versus Capecitabine + Lapatinib in Participants With HER2-positive Locally Advanced or Metastatic Breast Cancer | Phase 3 | Completed | 991 | Hong Kong | 2009-02 – 2015-09 |
| [NCT00424255](https://clinicaltrials.gov/study/NCT00424255) | Study Of Adjuvant Lapatinib In High-Risk Head And Neck Cancer Subjects After Surgery | Phase 3 | Completed | 688 | GSK Investigational Site | 2006-12 – 2013-11 |
| [NCT01808573](https://clinicaltrials.gov/study/NCT01808573) | A Study of Neratinib Plus Capecitabine Versus Lapatinib Plus Capecitabine in Patients With HER2+ Metastatic Breast Cancer Who Have Received Two or Mor… | Phase 3 | Completed | 621 | Prince of Wales Hospital · Queen Elizabeth Hospital, Department of Clinical Oncology · Queen Mary Hospital, Department of Clinical Oncology，另有 3 間 | 2013-03-29 – 2019-12-09 |
| [NCT00680901](https://clinicaltrials.gov/study/NCT00680901) | LOGiC - Lapatinib Optimization Study in ErbB2 (HER2) Positive Gastric Cancer: A Phase III Global, Blinded Study Designed to Evaluate Clinical Endpoint… | Phase 3 | Completed | 545 | Novartis Investigative Site | 2008-06-04 – 2024-10-03 |
| [NCT00553358](https://clinicaltrials.gov/study/NCT00553358) | Neo ALTTO (Neoadjuvant Lapatinib and/or Trastuzumab Treatment Optimisation) Study | Phase 3 | Completed | 455 | Novartis Investigative Site | 2008-01-05 – 2019-12-23 |
| [NCT00281658](https://clinicaltrials.gov/study/NCT00281658) | Study In Women And Men With Metastatic Breast Cancer That Have Overexpression Of ErbB2 | Phase 3 | Completed | 444 | Novartis Investigative Site | 2006-01-02 – 2021-11-23 |
| [NCT01160211](https://clinicaltrials.gov/study/NCT01160211) | A Study to Compare the Safety and Efficacy of an Aromatase Inhibitor in Combination With Lapatinib, Trastuzumab or Both for the Treatment of Hormone R… | Phase 3 | Completed | 369 | Novartis Investigative Site | 2011-05-05 – 2022-06-06 |
| [NCT00508274](https://clinicaltrials.gov/study/NCT00508274) | Lapatinib +Capecitabine Treatment for Advanced Metastatic Breast Cancer in Women From China | Phase 3 | Terminated | 52 | Novartis Investigative Site | 2007-07-18 – 2020-07-01 |
| [NCT00777101](https://clinicaltrials.gov/study/NCT00777101) | Study Evaluating Neratinib Versus Lapatinib Plus Capecitabine For ErbB2 Positive Advanced Breast Cancer | Phase 2 | Completed | 233 | Department of Clinical Oncology, Tuen Mun Hospital · Queen Mary Hospital · UNIMED Medical Institute, Comprehensive Centre for Breast Diseases | 2009-02-04 – 2018-06-03 |
| [NCT02338245](https://clinicaltrials.gov/study/NCT02338245) | Study of ASLAN001 in Combination With Capecitabine in MBC That Has Failed on Prior Trastuzumab | Phase 2 | Completed | 200 | Hong Kong | 2014-12-29 – 2016-08-25 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 15 項，表中列出 12 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-lapatinib-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66822 | LAPATINIB TABLETS 250MG | 單一成分 | CHEMILL PHARMA LIMITED | 有效 |
| HK-67443 | TYKERB TABLETS 250MG | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-56194 | TYKERB TAB 250MG | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |

上表列出其中 3 張（共 4 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-lapatinib-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Lapatinib 在資料中有 4 項註冊，其中 4 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | lapatinib (as tosilate) | 4 |
| 註冊證持有商 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 2 |
| 註冊證持有商 | CHEMILL PHARMA LIMITED | 1 |
| 註冊證持有商 | STADA PHARMACEUTICALS (ASIA) LIMITED | 1 |
| 製劑類別 | 單一成分 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 4 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-lapatinib-1 -->

## 細胞毒性

Lapatinib 為抗腫瘤藥物（標靶藥物，EGFR/HER2 酪胺酸激酶抑制劑）。

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（酪胺酸激酶抑制劑） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單；依下列知識圖譜禁忌疾病，建議留意肝功能、心功能與 QT 間期、電解質（鉀） |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

---

## 安全性考量

- **知識圖譜標示的禁忌相關疾病**（來自模型知識圖譜，非仿單文字）：long QT 症候群、家族性 long QT 症候群、尖端扭轉型心室頻脈 (torsades de pointes)、肝衰竭、缺鉀症、間質性肺病、藥物性肝損傷、心衰竭。
- **藥物交互作用**：資料庫共查得 100 筆，以下為部分範例：
  - **嚴重 (Major)**：Loperamide、Clarithromycin
  - **中度 (Moderate)**：Famotidine、Ranitidine、Cimetidine、Omeprazole、Rabeprazole、Dexlansoprazole（制酸劑與氫離子幫浦抑制劑類）；Dexamethasone、Hydrocortisone、Betamethasone、Triamcinolone、Budesonide（類固醇類）；Aprepitant、Pioglitazone、Saxagliptin 等

仿單層級的警語與禁忌資料尚未取得，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 僅有模型預測分數（0.9930），沒有任何臨床試驗或文獻佐證，證據等級為 L5。
- Lapatinib 的 EGFR/HER2 抑制機轉與 DFSP 的 PDGFRB 驅動機轉缺乏直接關聯；DFSP 已有 imatinib 這類更合乎機轉的標靶治療。

**若要推進需要：**
- 取得完整的作用機轉 (MOA) 資料，並釐清 EGFR/HER2 與 DFSP 的潛在關聯。
- 進行文獻與臨床試驗的系統性檢索，並補充前臨床（細胞或動物模型）驗證。
- 取得香港仿單的警語與禁忌資料，完成安全性篩選（尤其是 QT 延長、肝毒性、心功能與間質性肺病風險）。
- 確認劑型與給藥途徑的相容性。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Tykerb (lapatinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eee37f88-ec6a-4c30-b8aa-e2c71f93088c) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 4 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 12 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

