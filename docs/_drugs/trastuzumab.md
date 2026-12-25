---
layout: default
title: Trastuzumab
parent: 僅模型預測 (L5)
nav_order: 896
evidence_level: L5
indication_count: 6
monitor_inn: "TRASTUZUMAB"
predicted_indications: ["malignant cutaneous granular cell skin tumor", "ectomesenchymoma", "human herpesvirus 8-related tumor", "middle ear neuroendocrine tumor", "kidney pelvis sarcomatoid transitional cell carcinoma", "prostatic urethra urothelial carcinoma"]
last_modified_at: 2026-12-15
description: "Trastuzumab：預測新適應症為惡性皮膚顆粒細胞瘤 (malignant cutaneous granular cell skin tumor)（證據等級 L5）。香港藥劑製品註冊：15 張（有效 13 張）"
---

# Trastuzumab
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

## Trastuzumab: 惡性皮膚顆粒細胞瘤 (malignant cutaneous granular cell skin tumor)
{: .text-alpha }

## 一句話總結

Trastuzumab 是一種針對 HER2 的藥物，在知識圖譜中記錄的原適應症為 HER2 陽性乳癌。
TxGNN 模型預測它可能對**惡性皮膚顆粒細胞瘤 (malignant cutaneous granular cell skin tumor)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 惡性皮膚顆粒細胞瘤 (malignant cutaneous granular cell skin tumor) |
| TxGNN 預測分數 | 0.9948 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 13 張／共 15 張） |
| 許可證數 | 15 張（有效 13 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Trastuzumab 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「HER2（或 c-erbB2）原致癌基因編碼一種 185 kDa 之跨膜受體蛋白，其結構與表皮生長因子受體相關。Trastuzumab 產品已於體外試驗及動物中證實可抑制過度表現 HER2 之人類腫瘤細胞增生。」英文原文："The HER2 (or c-erbB2) proto-oncogene encodes a transmembrane receptor protein of 185 kDa, which is structurally related to the epidermal growth factor receptor. Trastuzumab products have been shown, in both in vitro assays and in animals, to inhibit the proliferation of human tumor cells that overexpress HER2."（[DailyMed: Ogivri (trastuzumab-dkst) prescribing information, Biocon Biologics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6465b44-a6dd-f99c-d009-6851cf05169c)，版本日期 2026-06-26；查閱日期 2026-11-19）。根據已知資訊，Trastuzumab 是靶向 HER2（ERBB2）的單株抗體，在 HER2 陽性乳癌中的角色已被知識圖譜記錄，但尚無資料說明它如何作用於這個新適應症。

惡性皮膚顆粒細胞瘤是罕見腫瘤，目前沒有已確立的 HER2 依賴性。這個預測僅來自 TxGNN 的高分（0.9948），沒有任何臨床或文獻資料佐證。若要建立合理的機轉依據，必須先確認該腫瘤是否有 HER2 表現或擴增。

其他排名較前的預測（如 ectomesenchymoma、HHV-8 相關腫瘤、中耳神經內分泌腫瘤）同樣缺乏 HER2 相關證據。排名較後的泌尿上皮癌（腎盂肉瘤樣移行細胞癌、前列腺尿道泌尿上皮癌）因部分泌尿上皮癌有 HER2 過度表現，生物學上相對較有討論空間，但目前同樣沒有試驗或文獻支持。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin hk-lt-20261225-trastuzumab-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Trastuzumab 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00490139](https://clinicaltrials.gov/study/NCT00490139) | ALTTO (Adjuvant Lapatinib And/Or Trastuzumab Treatment Optimisation) Study; BIG 2-06/N063D | Phase 3 | Completed | 8381 | Novartis Investigative Site | 2007-05-16 – 2021-07-01 |
| [NCT01358877](https://clinicaltrials.gov/study/NCT01358877) | A Study of Pertuzumab in Addition to Chemotherapy and Trastuzumab as Adjuvant Therapy in Participants With Human Epidermal Growth Receptor 2 (HER2)-Po… | Phase 3 | Completed | 4804 | Queen Mary Hospital; Dept. of Clinical Oncology · Queen Mary Hospital; Surgery | 2011-11-08 – 2024-11-28 |
| [NCT00625898](https://clinicaltrials.gov/study/NCT00625898) | BETH Study: Treatment of HER2 Positive Breast Cancer With Chemotherapy Plus Trastuzumab vs Chemotherapy Plus Trastuzumab Plus Bevacizumab | Phase 3 | Terminated | 3509 | Prince of Wales Hospital · Queen Elizabeth Hospital | 2008-04 – 2014-07 |
| [NCT01702571](https://clinicaltrials.gov/study/NCT01702571) | A Study of Trastuzumab Emtansine in Participants With Human Epidermal Growth Factor Receptor 2 (HER2)-Positive Breast Cancer Who Have Received Prior A… | Phase 3 | Completed | 2185 | Princess Margaret Hospital; Oncology · Prince of Wales Hosp; Dept. Of Clinical Onc | 2012-11-27 – 2020-07-31 |
| [NCT01966471](https://clinicaltrials.gov/study/NCT01966471) | A Study of Trastuzumab Emtansine (Kadcyla) Plus Pertuzumab (Perjeta) Following Anthracyclines in Comparison With Trastuzumab (Herceptin) Plus Pertuzum… | Phase 3 | Completed | 1846 | Princess Margaret Hospital; Oncology · Tuen Mun Hospital; Clinical Oncology · Queen Mary Hospital; Dept of Surgery | 2014-01-31 – 2021-06-04 |
| [NCT01772472](https://clinicaltrials.gov/study/NCT01772472) | A Study of Trastuzumab Emtansine Versus Trastuzumab as Adjuvant Therapy in Patients With HER2-Positive Breast Cancer Who Have Residual Tumor in the Br… | Phase 3 | Completed | 1486 | Queen Mary Hospital · Tuen Mun Hospital · Pamela Youde Nethersole Eastern Hospital | 2013-04-03 – 2024-05-23 |
| [NCT01572038](https://clinicaltrials.gov/study/NCT01572038) | A Study of Pertuzumab in Combination With Trastuzumab (Herceptin) and a Taxane in First-Line Treatment in Participants With Human Epidermal Growth Fac… | Phase 3 | Completed | 1436 | Queen Elizabeth Hospital; Clinical Oncology | 2012-06-01 – 2019-09-20 |
| [NCT04873362](https://clinicaltrials.gov/study/NCT04873362) | A Study Evaluating the Efficacy and Safety of Adjuvant Atezolizumab or Placebo and Trastuzumab Emtansine for Participants With HER2-Positive Breast Ca… | Phase 3 | Active Not Recruiting | 1188 | Queen Mary Hospital · Pamela Youde Nethersole Eastern Hospital · Tuen Mun Hospital | 2021-05-04 – 2034-10-02 |
| [NCT07060807](https://clinicaltrials.gov/study/NCT07060807) | A Clinical Study of Patritumab Deruxtecan to Treat Breast Cancer (MK-1022-016) | Phase 3 | Recruiting | 1000 | Prince of Wales Hospital ( Site 3301) · Princess Margaret Hospital. ( Site 3302) · Queen Mary Hospital ( Site 3300)，另有 1 間 | 2025-07-21 – 2033-07-14 |
| [NCT00829166](https://clinicaltrials.gov/study/NCT00829166) | A Study of Trastuzumab Emtansine Versus Capecitabine + Lapatinib in Participants With HER2-positive Locally Advanced or Metastatic Breast Cancer | Phase 3 | Completed | 991 | Hong Kong | 2009-02 – 2015-09 |
| [NCT06764875](https://clinicaltrials.gov/study/NCT06764875) | A Phase Ⅲ Study of Rilvegostomig in Combination With Fluoropyrimidine and Trastuzumab Deruxtecan as the First-line Treatment for HER2-positive Gastric… | Phase 3 | Recruiting | 840 | Research Site | 2025-03-01 – 2030-12-09 |
| [NCT00567190](https://clinicaltrials.gov/study/NCT00567190) | A Study to Evaluate Pertuzumab + Trastuzumab + Docetaxel vs. Placebo + Trastuzumab + Docetaxel in Previously Untreated HER2-Positive Metastatic Breast… | Phase 3 | Completed | 808 | Pamela Youde Nethersole Eastern Hospital; Clinical Oncology · Prince of Wales Hosp; Dept. Of Clinical Onc | 2008-02-12 – 2018-11-23 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 29 項，表中列出 12 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-trastuzumab-1 -->

## 香港上市資訊

以下列出 5 張主要許可證，其核准適應症文字在資料中未提供：

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-64165 | HERCEPTIN SOLUTION FOR INJECTION 600MG/5ML (FOR SUBCUTANEOUS USE ONLY) | 單一成分 | ROCHE HONG KONG LIMITED | 有效 |
| HK-50618 | HERCEPTIN POWDER FOR INJ 150MG | 單一成分 | ROCHE HONG KONG LIMITED | 有效 |
| HK-67312 | TRAZIMERA POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 150MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 已註銷 |
| HK-66513 | HERZUMA POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 150MG | 單一成分 | CELLTRION HEALTHCARE HONG KONG LIMITED | 有效 |
| HK-66599 | KANJINTI POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 150MG | 單一成分 | AMGEN HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 15 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-trastuzumab-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Trastuzumab 在資料中有 15 項註冊，其中 13 項仍在現行名單，2 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | trastuzumab | 8 |
| 有效成分組合（註冊名單原文） | -; trastuzumab | 3 |
| 有效成分組合（註冊名單原文） | pertuzumab; trastuzumab | 2 |
| 註冊證持有商 | ROCHE HONG KONG LIMITED | 7 |
| 註冊證持有商 | CELLTRION HEALTHCARE HONG KONG LIMITED | 2 |
| 註冊證持有商 | AMGEN HONG KONG LIMITED | 2 |
| 註冊證持有商 | PRIMEDICA LIMITED | 2 |
| 製劑類別 | 單一成分 | 11 |
| 製劑類別 | 複方 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 13 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-trastuzumab-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（抗 HER2 單株抗體） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單的警語與注意事項 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

## 安全性考量

- **藥物交互作用**：資料共收錄 94 筆交互作用。其中列為嚴重（Major）的包括 Deferiprone、Samarium (153Sm) lexidronam、Adalimumab、Baricitinib；列為中度（Moderate）的包括 Warfarin、Dicoumarol、Paclitaxel、Zidovudine、Azathioprine、Alemtuzumab 等。以上僅為部分清單。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測僅有模型分數支持，沒有任何直接研究該疾病的臨床試驗或文獻，證據等級為 L5。
- 惡性皮膚顆粒細胞瘤沒有已知的 HER2 依賴性，機轉依據不足。

**若要推進需要：**
- 檢測該腫瘤檢體的 HER2 表現或擴增狀態
- 針對此疾病與 HER2 靶向治療進行系統性文獻與試驗檢索
- 取得 Trastuzumab 的作用機轉資料與完整原廠仿單（警語、禁忌症）
- 若 HER2 證據不足，可改為優先評估泌尿上皮癌類（如腎盂肉瘤樣移行細胞癌、前列腺尿道泌尿上皮癌）作為較合理的研究問題

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Ogivri (trastuzumab-dkst) prescribing information, Biocon Biologics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6465b44-a6dd-f99c-d009-6851cf05169c) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 13 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 12 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

