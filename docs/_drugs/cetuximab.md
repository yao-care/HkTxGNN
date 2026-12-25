---
layout: default
title: Cetuximab
parent: 僅模型預測 (L5)
nav_order: 182
evidence_level: L5
indication_count: 10
monitor_inn: "Cetuximab"
predicted_indications: ["non-seminomatous lesion", "ductal or ductular proliferation", "bronchial adenomas/carcinoids childhood", "chondroid hamartoma", "tumor of testis and paratestis", "odontogenic cyst", "thyroglossal duct cyst", "cystic neoplasm", "epiglottis neoplasm", "pre-malignant neoplasm"]
last_modified_at: 2026-11-24
description: "Cetuximab：預測新適應症為非精原細胞瘤病灶 (Non-seminomatous Lesion)（證據等級 L5）。原適應症：香港許可證資料未提供核准適應症文字。知識圖譜記錄的關聯為大腸直腸癌、頭頸部鱗狀細胞癌等"
---

# Cetuximab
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

## Cetuximab：從大腸直腸癌與頭頸部鱗狀細胞癌，到非精原細胞瘤病灶 (Non-seminomatous Lesion)
{: .text-alpha }

## 一句話總結

Cetuximab 是一種 EGFR 單株抗體，知識圖譜記錄它與大腸直腸癌、頭頸部鱗狀細胞癌等疾病有關聯。
TxGNN 模型預測它可能對**非精原細胞瘤病灶 (Non-seminomatous Lesion)** 有效。
但本報告彙整的資料中**沒有臨床試驗，也沒有文獻**直接支持這個方向，目前只有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證資料未提供核准適應症文字。知識圖譜記錄的關聯為大腸直腸癌、頭頸部鱗狀細胞癌等（僅為知識圖譜關聯，不等同核准適應症） |
| 預測新適應症 | 非精原細胞瘤病灶 (Non-seminomatous Lesion) |
| TxGNN 預測分數 | 0.9995 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Cetuximab 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「表皮生長因子受體（EGFR, HER1, c-ErbB-1）是一種跨膜醣蛋白，屬於第 I 型受體酪胺酸激酶亞家族的成員，該亞家族包括 EGFR、HER2、HER3 及 HER4。EGFR 在許多正常上皮組織中持續性表現，包括皮膚及毛囊。[…] Cetuximab 會特異性地與正常細胞及腫瘤細胞上的 EGFR 結合，並競爭性地抑制表皮生長因子（EGF）及其他配體（例如轉化生長因子-α）的結合。」英文原文："The epidermal growth factor receptor (EGFR, HER1, c-ErbB-1) is a transmembrane glycoprotein that is a member of a subfamily of type I receptor tyrosine kinases including EGFR, HER2, HER3, and HER4. The EGFR is constitutively expressed in many normal epithelial tissues, including the skin and hair follicle. […] Cetuximab binds specifically to the EGFR on both normal and tumor cells, and competitively inhibits the binding of epidermal growth factor (EGF) and other ligands, such as transforming growth factor-alpha."（[DailyMed: Erbitux (cetuximab) prescribing information, ImClone LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8bc6397e-4bd8-4d37-a007-a327e4da34d9)，版本日期 2026-04-16；查閱日期 2026-11-19）。根據藥理資料，Cetuximab 是結合表皮生長因子受體 (EGFR) 的抗體。它用於 EGFR 表現的轉移性大腸直腸癌，也與放射線治療併用於鱗狀細胞來源的頭頸癌。

模型預測的新適應症是非精原細胞瘤（非精原細胞生殖細胞）病灶。目前沒有資料顯示這類病灶依賴 EGFR 訊號，因此無法建立機轉上的合理連結。

這個預測目前只是模型分數，沒有任何試驗或文獻佐證，應視為待驗證的假說。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin hk-lt-20261225-cetuximab-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Cetuximab 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00148798](https://clinicaltrials.gov/study/NCT00148798) | Study of Cisplatin/Vinorelbine +/- Cetuximab as First-line Treatment of Advanced Non Small Cell Lung Cancer (FLEX) | Phase 3 | Completed | 1861 | Research Site | 2004-10 – 2012-05 |
| [NCT00063141](https://clinicaltrials.gov/study/NCT00063141) | Study of Irinotecan and Cetuximab Versus Irinotecan as Second-Line Treatment in Patients With Metastatic, EGFR-Positive Colorectal Cancer | Phase 3 | Completed | 1302 | ImClone Investigational Site | 2003-04 – 2007-10 |
| [NCT00154102](https://clinicaltrials.gov/study/NCT00154102) | Cetuximab Combined With Irinotecan in First-line Therapy for Metastatic Colorectal Cancer (CRYSTAL) | Phase 3 | Completed | 1221 | Research Site | 2004-05 – 2011-03 |
| [NCT01001377](https://clinicaltrials.gov/study/NCT01001377) | ASPECCT: A Study of Panitumumab Efficacy and Safety Compared to Cetuximab in Patients With KRAS Wild-Type Metastatic Colorectal Cancer | Phase 3 | Completed | 1010 | Research Site | 2010-02-02 – 2017-03-07 |
| [NCT00678535](https://clinicaltrials.gov/study/NCT00678535) | Erbitux in Combination With Xeloda and Cisplatin in Advanced Esophago-gastric Cancer | Phase 3 | Completed | 904 | Research site | 2008-06 – 2013-02 |
| [NCT06750094](https://clinicaltrials.gov/study/NCT06750094) | A Study of Amivantamab and FOLFIRI Versus Cetuximab/Bevacizumab and FOLFIRI in Participants With KRAS/NRAS and BRAF Wild-type Colorectal Cancer Who Ha… | Phase 3 | Recruiting | 700 | Queen Mary Hospital · Prince Of Wales Hospital | 2024-12-12 – 2029-04-13 |
| [NCT01810913](https://clinicaltrials.gov/study/NCT01810913) | Testing Docetaxel-Cetuximab or the Addition of an Immunotherapy Drug, Atezolizumab, to the Usual Chemotherapy and Radiation Therapy in High-Risk Head… | Phase 2/3 | Suspended | 613 | Chinese University of Hong Kong-Prince of Wales Hospital | 2013-03-22 – 2028-12-31 |
| [NCT06997497](https://clinicaltrials.gov/study/NCT06997497) | A Clinical Study of Calderasib (MK-1084) With Targeted Therapy and Chemotherapy in People With Colorectal Cancer (MK-1084-012/KANDLELIT-012) | Phase 3 | Recruiting | 477 | Prince of Wales Hospital. ( Site 0500) · Queen Mary Hospital ( Site 0501) | 2025-07-16 – 2030-10-27 |
| [NCT04793958](https://clinicaltrials.gov/study/NCT04793958) | Phase 3 Study of MRTX849 With Cetuximab vs Chemotherapy in Patients With Advanced Colorectal Cancer With KRAS G12C Mutation (KRYSTAL-10) | Phase 3 | Active Not Recruiting | 461 | Local Institution - 010-048 · Local Institution - 010-046 | 2021-06-24 – 2026-10-23 |
| [NCT02105636](https://clinicaltrials.gov/study/NCT02105636) | Trial of Nivolumab vs Therapy of Investigator's Choice in Recurrent or Metastatic Head and Neck Carcinoma (CheckMate 141) | Phase 3 | Completed | 361 | Local Institution | 2014-05-29 – 2021-09-10 |
| [NCT05786924](https://clinicaltrials.gov/study/NCT05786924) | Phase 1/2 Trial of S241656 in Selected RAS/MAPK Mutation- Positive Malignancies | Phase 1/2 | Recruiting | 623 | Queen Mary Hospital · Prince of Wales | 2023-04-18 – 2028-06 |
| [NCT05410145](https://clinicaltrials.gov/study/NCT05410145) | A Study of D3S-001 Monotherapy or Combination Therapy in Subjects With Advanced Solid Tumors With a KRAS p.G12C Mutation | Phase 1/2 | Recruiting | 442 | D3 Bio Investigative Site 0501 | 2022-08-03 – 2028-12-01 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 18 項，表中列出 12 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-cetuximab-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-57484 | ERBITUX SOLN FOR INFUSION 5MG/ML | 單一成分 | MERCK PHARMACEUTICAL (HK) LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-cetuximab-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Cetuximab 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | cetuximab | 1 |
| 註冊證持有商 | MERCK PHARMACEUTICAL (HK) LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-cetuximab-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（抗 EGFR 單株抗體） |
| 骨髓抑制風險 | 請參考原廠仿單 |
| 致吐性分級 | 請參考原廠仿單 |
| 監測項目 | 請參考原廠仿單。相關文獻提到須留意嚴重輸注反應與皮膚disorders |
| 處置防護 | 請參考原廠仿單與院內抗腫瘤藥物處置規範 |

## 安全性考量

- **藥物交互作用**：資料庫共記錄 19 筆藥物交互作用（另有 1 筆為 EGFR 標靶資訊，非交互作用）。
  - **嚴重 (Major)**：Aminolevulinic acid、Thalidomide。
  - **中度 (Moderate)**：質子幫浦抑制劑（Rabeprazole、Omeprazole、Esomeprazole、Lansoprazole、Dexlansoprazole、Pantoprazole）。
  - **中度 (Moderate)**：化療藥物（Capecitabine、Fluorouracil、Cisplatin、Carboplatin、Oxaliplatin）。
  - **中度 (Moderate)**：其他藥物（Idelalisib、Methoxsalen、Verteporfin 等）。

其他警語與禁忌症請參考原廠仿單。

## 其他預測適應症概覽

同一份資料中還有其他預測，其中少數有部分證據。以下證據等級採保守判定：只有直接研究該疾病本身的研究才算數，只涉及相關疾病的一律視為 L5。

| 預測適應症 | TxGNN 分數 | 證據狀況 | 證據等級 |
|-----------|-----------|---------|---------|
| 導管或小導管增生 | 0.9995 | 文獻以胰臟癌的綜述與前臨床研究為主，並未直接研究此疾病。KRAS 突變可能導致抗 EGFR 抗體抗藥 | L5 |
| 囊性腫瘤 | 0.9995 | 有腺樣囊性癌與唾液腺癌的 Phase I/II 試驗與單臂 Phase II 研究（PMID 18804410），屬相關但不同的腫瘤，並非囊性腫瘤本身 | L5 |
| 癌前期腫瘤 | 0.9995 | NCT00524017 為已完成的 Phase II 單藥試驗（35 人），對象為高風險上呼吸消化道癌前病灶。結果未提供，規模小 | L2（僅限該部位，結果待確認） |
| 牙源性囊腫 | 0.9995 | 僅有 2 篇原發性骨內癌的病例報告，屬間接證據 | L5 |
| 睪丸腫瘤、支氣管腺瘤/類癌（兒童）、軟骨樣錯構瘤、甲狀舌管囊腫、會厭腫瘤 | 約 0.9995 | 無試驗或文獻。會厭鱗狀細胞癌可能已落在頭頸癌既有用途範圍內 | L5 |

## 結論與下一步

**決策：Hold**

**理由：**
- 排名第一的預測「非精原細胞瘤病灶」沒有任何臨床試驗或文獻，機轉上也看不出與 EGFR 的關聯，只有模型分數。
- 在其他預測中，只有「高風險上呼吸消化道癌前病灶」有直接的 Phase II 試驗，其餘大多只有間接證據。

**若要推進需要：**
- 取得香港仿單，確認核准適應症、警語與禁忌症。
- 補充詳細的作用機轉資料。
- 確認非精原細胞瘤病灶是否有 EGFR 表現，並檢索相關前臨床或臨床研究。
- 若考慮其他候選，優先取得 NCT00524017 的結果，並確認其研究設計。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Erbitux (cetuximab) prescribing information, ImClone LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8bc6397e-4bd8-4d37-a007-a327e4da34d9) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 12 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

