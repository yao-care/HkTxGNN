---
layout: default
title: Oxaliplatin
parent: 高證據等級 (L1-L2)
nav_order: 649
evidence_level: L2
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "OXALIPLATIN"
predicted_indications: ["malignant pleural mesothelioma", "malignant epithelioid mesothelioma", "sarcomatoid mesothelioma", "malignant visceral pleura tumor"]
description: "Oxaliplatin：預測新適應症為惡性胸膜間皮瘤 (malignant pleural mesothelioma)（證據等級 L2）。香港藥劑製品註冊：18 張（有效 18 張）"
---

# Oxaliplatin
{: .fs-9 }

證據等級: **L2** | 預測適應症: **4** 個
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

## Oxaliplatin: 惡性胸膜間皮瘤 (malignant pleural mesothelioma)
{: .text-alpha }

## 一句話總結

Oxaliplatin（奧沙利鉑）是第三代鉑類化療藥物，原本用於結腸惡性腫瘤的轉移治療。
TxGNN 模型預測它可能對**惡性胸膜間皮瘤 (Malignant Pleural Mesothelioma)** 有效，
目前有 **3 個臨床試驗登記**（其中 2 個直接針對間皮瘤）和 **19 篇文獻**支持這個方向，但現有活性屬中等程度。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 惡性胸膜間皮瘤 (malignant pleural mesothelioma) |
| TxGNN 預測分數 | 0.9968 |
| 證據等級 | L2 |
| 香港上市 | 上市中（有效許可證 18 張／共 18 張） |
| 許可證數 | 18 張（有效 18 張） |
| 建議決策 | Proceed with Guardrails |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Oxaliplatin 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Oxaliplatin 在生理溶液中經由取代不穩定的草酸配體，進行非酶性轉化，形成活性衍生物。過程中會形成數種短暫存在的反應性物質，包括單水合及二水合 DACH 鉑，這些物質會與巨分子共價結合。」英文原文："Oxaliplatin undergoes nonenzymatic conversion in physiologic solutions to active derivatives via displacement of the labile oxalate ligand. Several transient reactive species are formed, including monoaquo and diaquo DACH platinum, which covalently bind with macromolecules."（[DailyMed: oxaliplatin prescribing information, Gland Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a6f89dc3-a594-4b5b-8728-272e20c1ecb5)，版本日期 2026-08-24；查閱日期 2026-11-19）。根據已知資訊，Oxaliplatin 是鉑類 DNA 交聯劑，會形成股內加成物（intrastrand adducts），抑制 DNA 複製與轉錄。這與 cisplatin 的細胞毒性機轉相同，而 cisplatin 正是間皮瘤標準化療的骨幹。

原適應症（大腸癌轉移）與新適應症（間皮瘤）都是以鉑類為基礎的化療可以發揮作用的惡性腫瘤，因此機轉上具合理性。已有多項 Phase II 研究把 Oxaliplatin 與 gemcitabine、raltitrexed、vinorelbine 或 bortezomib 併用。

需要注意的是，報告的活性屬中等，與其他鉑類雙藥組合相近，並未明顯優於 cisplatin/pemetrexed 標準療法。另有一項研究（raltitrexed + oxaliplatin 作為二線治療）因無客觀反應而提前終止。極高的 TxGNN 分數與既有的臨床訊號一致，但不代表療效優越。

---

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00996385](https://clinicaltrials.gov/study/NCT00996385) | Phase 2 | 未知 | 29 | Bortezomib + Oxaliplatin 用於曾接受治療的胸膜或腹膜間皮瘤；結果未公布 |
| [NCT00859469](https://clinicaltrials.gov/study/NCT00859469) | Phase 2 | 完成 | 29 | Oxaliplatin + Gemcitabine 作為一線或二線治療胸膜或腹膜間皮瘤，評估反應率；樣本數小 |
| [NCT07532902](https://clinicaltrials.gov/study/NCT07532902) | Phase 1 | 招募中 | 60 | BMS-986504 合併標準療法用於 MTAP 缺失之轉移性實體瘤；Oxaliplatin 僅為可能的背景治療，間接相關 |

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [14609447](https://pubmed.ncbi.nlm.nih.gov/14609447/) | 2003 | Phase II | Clin Lung Cancer | Gemcitabine + Oxaliplatin 多中心研究，25 位間皮瘤病人 |
| [12525529](https://pubmed.ncbi.nlm.nih.gov/12525529/) | 2003 | Phase II | J Clin Oncol | Raltitrexed + Oxaliplatin 用於間皮瘤（70 位病人），顯示有活性 |
| [15639727](https://pubmed.ncbi.nlm.nih.gov/15639727/) | 2005 | Phase II | Lung Cancer | Vinorelbine + Oxaliplatin 作為未治療胸膜間皮瘤的一線治療 |
| [11989592](https://pubmed.ncbi.nlm.nih.gov/11989592/) | 2001 | Phase II | Tumori | Oxaliplatin + Raltitrexed 用於無法手術的胸膜間皮瘤之前導研究 |
| [19091133](https://pubmed.ncbi.nlm.nih.gov/19091133/) | 2008 | Phase II / 觀察性 | J Occup Med Toxicol | Gemcitabine + Oxaliplatin 用於 pemetrexed 治療後的間皮瘤 |
| [15893013](https://pubmed.ncbi.nlm.nih.gov/15893013/) | 2005 | Phase II | Lung Cancer | Raltitrexed + Oxaliplatin 作為二線治療無客觀反應（14 位病人），試驗提前終止 |
| [15261443](https://pubmed.ncbi.nlm.nih.gov/15261443/) | 2004 | Review | Lung Cancer | 間皮瘤化療的過去結果與新進展 |
| [12610498](https://pubmed.ncbi.nlm.nih.gov/12610498/) | 2003 | Review | Br J Cancer | 傳統細胞毒性藥物反應率很少超過 30%，新組合較有前景 |
| [10936465](https://pubmed.ncbi.nlm.nih.gov/10936465/) | 2000 | Review | Crit Rev Oncol Hematol | Oxaliplatin 臨床活性回顧 |
| [31455014](https://pubmed.ncbi.nlm.nih.gov/31455014/) | 2019 | 基礎研究 | Int J Mol Sci | 化療藥物（含 oxaliplatin）對免疫檢查點表現的影響，為合併免疫治療提供依據 |

---

<!-- review:begin hk-lt-20261225-oxaliplatin-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Oxaliplatin 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00263055](https://clinicaltrials.gov/study/NCT00263055) | MASCOT : Multicenter Asia Study in Adjuvant Treatment of Colon Cancer With OxaliplaTin/5FU-LV | Phase 4 | Completed | – | Sanofi-Aventis | 2004-08 |
| [NCT00069095](https://clinicaltrials.gov/study/NCT00069095) | A Study of Capecitabine (Xeloda) and Bevacizumab as a First-line Therapy in Patients With Metastatic Colorectal Cancer | Phase 3 | Completed | 2035 | Hong Kong | 2003-07 – 2009-04 |
| [NCT02872116](https://clinicaltrials.gov/study/NCT02872116) | Efficacy Study of Nivolumab Plus Ipilimumab or Nivolumab Plus Chemotherapy Against Chemotherapy in Stomach Cancer or Stomach/Esophagus Junction Cancer | Phase 3 | Completed | 2031 | Local Institution - 0191 · Local Institution - 0195 | 2016-10-12 – 2024-06-06 |
| [NCT00069121](https://clinicaltrials.gov/study/NCT00069121) | A Study of Xeloda (Capecitabine) Plus Oxaliplatin in Patients With Colon Cancer | Phase 3 | Completed | 1886 | Queen Mary Hospital; Surgery | 2003-04-18 – 2011-04-21 |
| [NCT03675737](https://clinicaltrials.gov/study/NCT03675737) | Pembrolizumab (MK-3475) Plus Chemotherapy Versus Placebo Plus Chemotherapy in Participants Gastric or Gastroesophageal Junction (GEJ) Adenocarcinoma (… | Phase 3 | Completed | 1579 | Prince of Wales Hospital ( Site 2503) · Princess Margaret Hospital. ( Site 2502) · Queen Mary Hospital ( Site 2501) | 2018-11-08 – 2025-03-03 |
| [NCT05568095](https://clinicaltrials.gov/study/NCT05568095) | A Clinical Trial of a New Combination Treatment, Domvanalimab and Zimberelimab, Plus Chemotherapy, for People With an Upper Gastrointestinal Tract Can… | Phase 3 | Completed | 1040 | Research Site | 2022-11-21 – 2026-08-28 |
| [NCT04662710](https://clinicaltrials.gov/study/NCT04662710) | Efficacy and Safety of Lenvatinib (E7080/MK-7902) Plus Pembrolizumab (MK-3475) Plus Chemotherapy in Participants With Advanced/Metastatic Gastroesopha… | Phase 3 | Completed | 895 | Prince of Wales Hospital ( Site 2503) · Princess Margaret Hospital. ( Site 2502) · Queen Mary Hospital ( Site 2501) | 2020-12-30 – 2026-03-30 |
| [NCT04949256](https://clinicaltrials.gov/study/NCT04949256) | Efficacy and Safety of Pembrolizumab (MK-3475) Plus Lenvatinib (E7080/MK-7902) Plus Chemotherapy in Participants With Metastatic Esophageal Carcinoma… | Phase 3 | Terminated | 863 | Queen Mary Hospital ( Site 4001) · Queen Elizabeth Hospital. ( Site 4004) | 2021-07-28 – 2026-05-20 |
| [NCT06764875](https://clinicaltrials.gov/study/NCT06764875) | A Phase Ⅲ Study of Rilvegostomig in Combination With Fluoropyrimidine and Trastuzumab Deruxtecan as the First-line Treatment for HER2-positive Gastric… | Phase 3 | Recruiting | 840 | Research Site | 2025-03-01 – 2030-12-09 |
| [NCT04210115](https://clinicaltrials.gov/study/NCT04210115) | Study of Pembrolizumab (MK-3475) Versus Placebo in Participants With Esophageal Carcinoma Who Are Receiving Chemotherapy and Radiation Therapy (MK-347… | Phase 3 | Completed | 703 | Pamela Youde Nethersole Eastern Hospital ( Site 0543) · Princess Margaret Hospital. ( Site 0542) · Queen Mary Hospital ( Site 0541) | 2020-02-28 – 2026-06-26 |
| [NCT01662869](https://clinicaltrials.gov/study/NCT01662869) | A Study of Onartuzumab in Combination With mFOLFOX6 in Participants With Metastatic HER2-Negative and MET-Positive Gastroesophageal Cancer | Phase 3 | Completed | 564 | Hong Kong | 2012-11 – 2015-12 |
| [NCT00680901](https://clinicaltrials.gov/study/NCT00680901) | LOGiC - Lapatinib Optimization Study in ErbB2 (HER2) Positive Gastric Cancer: A Phase III Global, Blinded Study Designed to Evaluate Clinical Endpoint… | Phase 3 | Completed | 545 | Novartis Investigative Site | 2008-06-04 – 2024-10-03 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 25 項，表中列出 12 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-oxaliplatin-1 -->

## 香港上市資訊

香港含本藥成分的許可證皆為單方注射劑（張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表），主要如下。資料中未提供劑型與核准適應症文字。

<!-- review:begin hk-lic-20261201s-oxaliplatin-1 -->

> **查核更正（2026-12-01）**：原文為「香港共有 18 張有效的單方許可證（均為注射濃縮液），主要如下。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-oxaliplatin-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-55336 | ELOXATIN CONCENTRATE FOR SOLUTION FOR INFUSION 5MG/ML | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |
| HK-63464 | OXALIPLATIN HOSPIRA CONCENTRATE FOR SOLUTION FOR INFUSION 50MG/10ML | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-62512 | OXALIPLATIN SANDOZ CONCENTRATE FOR SOLUTION FOR INFUSION 100MG/20ML | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-57283 | OXALIPLATIN-TEVA CONC FOR SOLN FOR INFUSION 5MG/ML | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-59547 | OXITAN INJ 5MG / ML | 單一成分 | FRESENIUS KABI HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 18 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-oxaliplatin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Oxaliplatin 在資料中有 18 項註冊，其中 18 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | oxaliplatin | 18 |
| 註冊證持有商 | THE INTERNATIONAL MEDICAL COMPANY LIMITED | 3 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 2 |
| 註冊證持有商 | JACOBSON MARKETING LIMITED | 2 |
| 註冊證持有商 | HONG KONG MEDICAL SUPPLIES LTD | 2 |
| 註冊證持有商 | ADVAGEN (H.K.) LIMITED | 2 |
| 註冊證持有商 | 其餘 5 項 | 7 |
| 製劑類別 | 單一成分 | 18 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 18 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-oxaliplatin-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（鉑類，DNA 交聯劑） |
| 骨髓抑制風險 | 中度（本次資料未含詳細毒性描述，請以仿單為準） |
| 致吐性分級 | 中度（依藥物類別判斷） |
| 監測項目 | CBC（含分類）、肝腎功能、電解質、周邊神經症狀 |
| 處置防護 | 需依細胞毒性藥物處置規範操作 |

---

## 安全性考量

- **知識圖譜標示的相關疾病風險（非仿單文字）**：腎臟疾病、肝臟疾病、膽囊疾病、周邊神經系統疾病／周邊神經病變、間質性肺病、肺纖維化、膿輸尿管。
- **藥物交互作用**：資料庫共查得 100 筆，以下為部分範例。
  - **嚴重 (Major)**：Dolasetron
  - **中度 (Moderate)**：Famotidine、Amphotericin B、Loperamide、Mesalazine、Metronidazole、Clarithromycin、Vancomycin、Levofloxacin、Palonosetron 等

完整的警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 有 1 個已完成的 Phase II 試驗（NCT00859469）以及多項直接針對間皮瘤的 Phase II 研究，且機轉與標準鉑類療法相同。但試驗規模小，活性僅屬中等，沒有證據顯示優於現行標準療法，因此以「研究問題」層級推進較為恰當。
- 其他預測適應症（上皮樣、肉瘤樣間皮瘤、惡性臟層胸膜腫瘤）的證據多為間接或僅限腹膜間皮瘤，宜暫緩（Hold）。

**若要推進需要：**
- 與 cisplatin/pemetrexed 標準療法進行比較的隨機對照試驗，或至少較大型的 Phase II 研究
- 補充詳細的作用機轉（MOA）資料
- 取得香港衛生署仿單的警語與禁忌症資料，完成安全性篩選
- 針對腎、肝、周邊神經與肺部疾病族群的安全性監測計畫
- 釐清是否適用於特定組織亞型，以及與免疫檢查點抑制劑合併的可能性

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: oxaliplatin prescribing information, Gland Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a6f89dc3-a594-4b5b-8728-272e20c1ecb5) |
| 2026-12-01 | 「18 張有效單方（均注射濃縮液）」→「皆為單方注射劑」＋指向表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 18 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 12 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

