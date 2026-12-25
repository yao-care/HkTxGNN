---
layout: default
title: Ifosfamide
parent: 僅模型預測 (L5)
nav_order: 457
evidence_level: L5
indication_count: 10
monitor_inn: "IFOSFAMIDE"
predicted_indications: ["female breast carcinoma", "unclassified myelodysplastic syndrome", "partial deletion of the long arm of chromosome 5", "refractory cytopenia of childhood", "severe congenital hypochromic anemia with ringed sideroblasts", "aregenerative anemia", "rhabdomyosarcoma (disease)", "myelodysplastic syndrome", "monocytic leukemia", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
last_modified_at: 2026-12-15
description: "Ifosfamide：預測新適應症為女性乳癌 (Female Breast Carcinoma)（證據等級 L5）。原適應症：香港許可證資料未載明核准適應症文字"
---

# Ifosfamide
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

## Ifosfamide：從香港許可證未載明的原適應症到女性乳癌
{: .text-alpha }

## 一句話總結

Ifosfamide（異環磷醯胺）是一種烷化劑類化療藥物，香港許可證資料未載明其核准適應症。
TxGNN 模型預測它可能對**女性乳癌 (Female Breast Carcinoma)** 有效。
目前有 **6 個臨床試驗**和 **20 篇文獻**與此方向相關，但多為較早期的 Phase 2 研究、回顧與世代研究，缺乏已完成的 Phase 3 RCT。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證資料未載明核准適應症文字 |
| 預測新適應症 | 女性乳癌 (Female Breast Carcinoma) |
| TxGNN 預測分數 | 0.9991 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 4 張） |
| 許可證數 | 4 張（有效 3 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ifosfamide 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Ifosfamide 是一種前驅藥，需經肝臟細胞色素 P450 同功酶進行代謝活化，才能發揮其細胞毒性活性。活化作用係經由環上碳原子的羥基化，形成不穩定的中間產物 4-hydroxyifosfamide 及其開環的醛式互變異構物，後者分解後產生具細胞毒性及泌尿道毒性的化合物丙烯醛（acrolein），以及具烷化作用的 isophosphoramide mustard。」英文原文："Ifosfamide is a prodrug that requires metabolic activation by hepatic cytochrome P450 isoenzymes to exert its cytotoxic activity. Activation occurs by hydroxylation at the ring carbon atom forming the unstable intermediate 4-hydroxyifosfamide and its ring-opened aldo tautomer, which decomposes to yield the cytotoxic and urotoxic compound acrolein and an alkylating isophosphoramide mustard."（[DailyMed: Ifex (ifosfamide) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b7241707-7538-4d1a-91e7-3a25a91e0b9a)，版本日期 2026-10-07；查閱日期 2026-11-19）。根據本報告彙整的資料，Ifosfamide 是需經肝臟 CYP450 活化的 DNA 烷化前驅藥。其活性代謝物 isophosphoramide mustard 會造成 DNA 交叉連結，使快速增生的細胞凋亡。

這種廣泛的細胞毒性機轉在乳癌上有合理性，特別是侵襲性或對化療反應不佳的亞型，例如化生性乳癌 (metaplastic breast cancer)、惡性葉狀瘤與放射線誘發的血管肉瘤。另有研究在乳癌組織微粒體中觀察到 CYP3A4、CYP2C9、CYP2B6 的表現與 Ifosfamide 的代謝，顯示腫瘤內可能有局部活化。

文獻回顧指出，Ifosfamide 單用於曾接受治療的晚期乳癌，反應率約為 7–30%。與其他對乳癌有效的藥物併用時，反應率更高。不過這些證據多來自 1990 年代至 2000 年代初期的研究，目前未見現代的大型對照試驗。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00026078](https://clinicaltrials.gov/study/NCT00026078) | Phase 2 | 未知 | 42 | Docetaxel 加 Ifosfamide 作為轉移性乳癌第一線治療，無隨機對照 |
| [NCT00012311](https://clinicaltrials.gov/study/NCT00012311) | Phase 2 | 未知 | 未提供 | 轉移性乳癌多週期高劑量化療與最佳化常規劑量化療的隨機比較，Ifosfamide 是否在方案中尚未確認 |
| [NCT00002854](https://clinicaltrials.gov/study/NCT00002854) | Phase 1 | 完成 | 33 | 含 Ifosfamide 的序貫高劑量多藥方案加自體幹細胞支持，用於晚期癌症，屬可行性與安全性研究 |
| [NCT00006032](https://clinicaltrials.gov/study/NCT00006032) | Phase 2 | 已終止 | 未提供 | Topotecan、Ifosfamide/Mesna、Etoposide 高劑量方案加自體幹細胞救援用於轉移性乳癌，無法單獨判斷 Ifosfamide 的貢獻 |
| [NCT00003086](https://clinicaltrials.gov/study/NCT00003086) | Phase 1/2 | 已終止 | 12 | 以 Samarium-153 為核心的雙次自體骨髓移植，Ifosfamide 僅屬背景預處理 |
| [NCT00020722](https://clinicaltrials.gov/study/NCT00020722) | Phase 2 | 已終止 | 7 | 幹細胞移植後給予活化 T 細胞，Ifosfamide 非主要試驗介入 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [14586149](https://pubmed.ncbi.nlm.nih.gov/14586149/) | 2003 | Review | Oncology | 晚期乳癌回顧：單用於曾治療患者反應率約 7–30%，併用有效藥物時反應率更佳，Mesna 改善泌尿毒性 |
| [39306877](https://pubmed.ncbi.nlm.nih.gov/39306877/) | 2024 | Cohort | Current Problems in Cancer | 化生性乳癌第一線使用含 Ifosfamide 化療的經驗，此類資料原本稀少 |
| [8918497](https://pubmed.ncbi.nlm.nih.gov/8918497/) | 1996 | Phase 2 | J Clin Oncol | Ifosfamide 加 Vinorelbine 作為轉移性乳癌第一線化療，評估療效與毒性 |
| [8445421](https://pubmed.ncbi.nlm.nih.gov/8445421/) | 1993 | Phase 2 | J Clin Oncol | Ifosfamide 加 Mitoxantrone 作為轉移性乳癌第一線化療 |
| [11932893](https://pubmed.ncbi.nlm.nih.gov/11932893/) | 2002 | Phase 2 | Cancer | Paclitaxel 24 小時輸注加 Ifosfamide，用於蒽環類抗藥的轉移性乳癌 |
| [9226029](https://pubmed.ncbi.nlm.nih.gov/9226029/) | 1997 | 臨床研究 | Tumori | Ifosfamide 加 Etoposide 用於曾治療的晚期乳癌，評估反應特性與毒性 |
| [11840607](https://pubmed.ncbi.nlm.nih.gov/11840607/) | 2001 | Phase 1 | JPMA | Ifosfamide 加 Doxorubicin 用於轉移性乳癌，測定最大耐受劑量 |
| [1390313](https://pubmed.ncbi.nlm.nih.gov/1390313/) | 1992 | 回顧 | Ann Oncol | Ifosfamide 單用於乳癌的客觀反應率約 20% |
| [1720382](https://pubmed.ncbi.nlm.nih.gov/1720382/) | 1991 | Review | Drugs | Ifosfamide/Mesna 的抗腫瘤活性、藥物動力學與療效回顧，多為非比較性研究 |
| [3286879](https://pubmed.ncbi.nlm.nih.gov/3286879/) | 1988 | Review | J Natl Cancer Inst | Ifosfamide 概述：在軟組織肉瘤與睾丸癌有明顯活性，其他疾病的療效仍待確認 |

<!-- review:begin hk-lt-20261225-ifosfamide-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Ifosfamide 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT03071822](https://clinicaltrials.gov/study/NCT03071822) | Combination Chemotherapy Including Cisplatin, Ifosfamide, Gemcitabine, L-asparaginase, Etoposide and Dexamethasone as Treatment of Newly Diagnosed and… | Phase 4 | Unknown | 50 | The University of Hong Kong | 2017-02-24 – 2022-02-28 |
| [NCT03007147](https://clinicaltrials.gov/study/NCT03007147) | Imatinib Mesylate and Combination Chemotherapy in Treating Patients With Newly Diagnosed Philadelphia Chromosome Positive Acute Lymphoblastic Leukemia | Phase 3 | Active Not Recruiting | 352 | Hong Kong Children's Hospital | 2017-08-08 – 2034-09-30 |
| [NCT03623087](https://clinicaltrials.gov/study/NCT03623087) | SIMPLE Chemotherapy for NK Lymphoma/Leukaemia | Phase 3 | Unknown | 68 | The University of Hong Kong | 2017-07-01 – 2020-06-30 |
| [NCT04154189](https://clinicaltrials.gov/study/NCT04154189) | A Study to Compare the Efficacy and Safety of Ifosfamide and Etoposide With or Without Lenvatinib in Children, Adolescents and Young Adults With Relap… | Phase 2 | Completed | 81 | Hong Kong Children's Hospital · Prince of Wales Hospital | 2020-03-23 – 2023-08-17 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 4 項，表中列出 4 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-ifosfamide-1 -->

## 香港上市資訊

香港許可證資料未載明劑型與核准適應症文字。

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-64831 | IFO-CELL N 1000 SOLUTION FOR INFUSION 1000MG | 單一成分 | HONG KONG MEDICAL SUPPLIES LTD | 已註銷 |
| HK-61271 | IFOSFAMIDE POWDER FOR SOLUTION FOR INFUSION 1G (QILU HAINAN) | 單一成分 | JINDUN PHARMA (H.K.) LIMITED | 有效 |
| HK-01322 | HOLOXAN INJ IV | 單一成分 | BAXTER HEALTHCARE LIMITED | 有效 |
| HK-50758 | ISOXAN FOR INJ 1000MG | 單一成分 | HEALTHCARE PHARMASCIENCE LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-ifosfamide-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Ifosfamide 在資料中有 4 項註冊，其中 3 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | ifosfamide | 3 |
| 註冊證持有商 | JINDUN PHARMA (H.K.) LIMITED | 1 |
| 註冊證持有商 | BAXTER HEALTHCARE LIMITED | 1 |
| 註冊證持有商 | HEALTHCARE PHARMASCIENCE LIMITED | 1 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-ifosfamide-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（烷化劑，Oxazaphosphorine 類） |
| 骨髓抑制風險 | 知識圖譜記錄其與白血球減少、血小板減少、貧血有禁忌關聯，文獻亦提及血液毒性，應視為需密切注意的風險 |
| 致吐性分級 | 請參考原廠仿單 |
| 監測項目 | 建議監測 CBC（含分類）、腎功能、肝功能、電解質（特別是鉀）與尿液檢查 |
| 處置防護 | 需依細胞毒性藥物處置規範操作；文獻指出需搭配 Mesna 以預防出血性膀胱炎與降低腎毒性 |

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（非仿單文字）：腎臟疾病、肝臟疾病、膽囊疾病、血小板減少、貧血、白血球減少、低血鉀、高膽紅素血症、Gilbert 症候群、腎小管酸中毒、Fanconi 症候群、膿尿輸尿管等。
- **藥物交互作用**：資料庫共記錄 100 筆，多數為中度。主要包括：
  - 抗黴菌藥：Amphotericin B（含脂質複合物）。
  - 胺基糖苷類：Kanamycin、Neomycin。
  - 磺醯脲類及促胰島素分泌劑：Chlorpropamide、Glimepiride、Glipizide、Glyburide、Tolazamide、Acetohexamide、Nateglinide、Repaglinide。
  - 其他：Bupropion、Aprepitant、Morphine、Metoclopramide、Scopolamine、Dronabinol、Nabilone。
  - Levofloxacin 為輕度。

完整警語與禁忌請以原廠仿單為準。

## 結論與下一步

**決策：Hold**

**理由：**
- 有多項針對乳癌的 Phase 2 研究、回顧與世代研究顯示 Ifosfamide 有活性，但缺乏已完成的 Phase 2/3 隨機對照試驗。試驗狀態多為未知或已終止，且多為併用方案，難以分離出 Ifosfamide 的獨立貢獻。
- 香港許可證資料也未載明核准適應症，加上明顯的骨髓、腎臟與泌尿毒性，目前不宜直接推進臨床使用。

**若要推進需要：**
- 與現行標準乳癌化療比較的對照試驗資料，或針對特定亞型（如化生性乳癌、惡性葉狀瘤）的前瞻性研究。
- 取得香港原廠仿單，確認核准適應症、警語與禁忌。
- 評估 Ifosfamide 相對於現行標準治療的療效與毒性取捨，並擬定骨髓、腎功能與泌尿毒性的監測與 Mesna 防護計畫。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Ifex (ifosfamide) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b7241707-7538-4d1a-91e7-3a25a91e0b9a) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 4 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

