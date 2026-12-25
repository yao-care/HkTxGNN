---
layout: default
title: Nintedanib
parent: 僅模型預測 (L5)
nav_order: 621
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "Nintedanib"
predicted_indications: ["dermatofibrosarcoma protuberans", "liposarcoma", "ovarian myxoid liposarcoma"]
description: "Nintedanib：預測新適應症為隆突性皮膚纖維肉瘤 (dermatofibrosarcoma protuberans)（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Nintedanib
{: .fs-9 }

證據等級: **L5** | 預測適應症: **3** 個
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

## Nintedanib: 隆突性皮膚纖維肉瘤 (dermatofibrosarcoma protuberans)
{: .text-alpha }

## 一句話總結

Nintedanib 原本用於非小細胞肺癌與特發性肺纖維化等肺部疾病的治療。
TxGNN 模型預測它可能對**隆突性皮膚纖維肉瘤 (Dermatofibrosarcoma Protuberans, DFSP)** 有效，
但目前**沒有臨床試驗**，僅有 **1 篇綜述文獻**間接支持這個方向，證據仍屬初步階段。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 隆突性皮膚纖維肉瘤 (dermatofibrosarcoma protuberans) |
| TxGNN 預測分數 | 0.9915 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Nintedanib 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Nintedanib 是一種小分子藥物，可抑制多種受體酪胺酸激酶（RTKs）及非受體酪胺酸激酶（nRTKs）。Nintedanib 可抑制下列 RTKs：血小板衍生生長因子受體（PDGFR）α 及 β、纖維母細胞生長因子受體（FGFR）1-3、血管內皮生長因子受體（VEGFR）1-3、群落刺激因子 1 受體（CSF1R），以及 Fms 樣酪胺酸激酶-3（FLT-3）。」英文原文："Nintedanib is a small molecule that inhibits multiple receptor tyrosine kinases (RTKs) and non-receptor tyrosine kinases (nRTKs). Nintedanib inhibits the following RTKs: platelet-derived growth factor receptor (PDGFR) α and β, fibroblast growth factor receptor (FGFR) 1-3, vascular endothelial growth factor receptor (VEGFR) 1-3, colony stimulating factor 1 receptor (CSF1R), and Fms-like tyrosine kinase-3 (FLT-3)."（[DailyMed: Nintedanib Capsules, 100 Mg And 150 Mg (nintedanib) prescribing information, EXELAN PHARMACEUTICALS INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=60d8104e-cb6c-4f4f-8159-95ed57346ffa)，版本日期 2026-04-21；查閱日期 2026-11-19）。根據已知資訊，Nintedanib 是一種多標靶酪胺酸激酶抑制劑，標靶包括 PDGFR-α/β、FGFR1-3 與 VEGFR1-3。其在肺纖維化與肺癌中的療效已被證實，機轉上可能適用於由 PDGFR 訊號驅動的腫瘤。

DFSP 的致病機轉為 COL1A1-PDGFB 融合基因，造成 PDGFR-β 持續性自分泌活化。Nintedanib 能抑制 PDGFR，因此在機轉上具合理性。

但需注意，Imatinib 已是 DFSP 確立的 PDGFR 標靶治療，Nintedanib 的額外價值目前並不明確。此外，現有的支持證據僅為一篇 2018 年關於 PDGFR 小分子抑制劑的綜述，並非針對 Nintedanib 的臨床資料。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [29408302](https://pubmed.ncbi.nlm.nih.gov/29408302/) | 2018 | Review | Pharmacological Research | 回顧 PDGFR 小分子抑制劑在腫瘤性疾病治療中的角色，屬間接證據，無 Nintedanib 專屬臨床數據 |

<!-- review:begin hk-lt-20261225-nintedanib-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Nintedanib 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT02149108](https://clinicaltrials.gov/study/NCT02149108) | Nintedanib (BIBF 1120) vs Placebo in Refractory Metastatic Colorectal Cancer (LUME-Colon 1) | Phase 3 | Completed | 768 | 1199.52.8501 Boehringer Ingelheim Investigational Site · 1199.52.8502 Boehringer Ingelheim Investigational Site · 1199.52.8503 Boehringer Ingelheim Investigational Site，另有 1 間 | 2014-09-25 – 2016-08-25 |
| [NCT00806819](https://clinicaltrials.gov/study/NCT00806819) | Lume Lung 2 : BIBF 1120 Plus Pemetrexed Compared to Placebo Plus Pemetrexed in 2nd Line Nonsquamous NSCLC | Phase 3 | Completed | 718 | Boehringer Ingelheim Investigational Site | 2008-12 – 2015-12 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-nintedanib-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-64605 | OFEV CAPSULES 150MG | 單一成分 | BOEHRINGER INGELHEIM (HK) LTD | 有效 |
| HK-64604 | OFEV CAPSULES 100MG | 單一成分 | BOEHRINGER INGELHEIM (HK) LTD | 有效 |

<!-- licenses:end -->

上表所列許可證皆為單方，持有者為 Boehringer Ingelheim (HK) Ltd。

<!-- review:begin hk-lic-20261201s-nintedanib-1 -->

> **查核更正（2026-12-01）**：原文為「兩張許可證皆為單方、有效狀態，持有者為 Boehringer Ingelheim (HK) Ltd。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-nintedanib-1 -->

<!-- review:begin hk-lf-20261225-nintedanib-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Nintedanib 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | nintedanib (as esilate) | 2 |
| 註冊證持有商 | BOEHRINGER INGELHEIM (HK) LTD | 2 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-nintedanib-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（多標靶酪胺酸激酶抑制劑） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單的警語與注意事項 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

## 安全性考量

- **藥物交互作用**：已查詢到 100 筆交互作用紀錄，以下列出部分：
  - **重大 (Major)**：Dexamethasone
  - **中度 (Moderate)**：Acetylsalicylic acid、Clarithromycin、Naltrexone、Rolapitant、Cobicistat
  - **中度 (Moderate)，抗凝血／抗血小板類**：Apixaban、Clopidogrel、Dalteparin、Cilostazol、Dipyridamole、Bivalirudin 等，併用時需留意出血風險

主要警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前僅有模型預測與一篇間接的綜述文獻，沒有任何 Nintedanib 用於 DFSP 的臨床試驗。
- Imatinib 已是標準的 PDGFR 標靶治療，Nintedanib 的增益價值不明。同時，安全性仿單資料尚未取得。

**若要推進需要：**
- 取得香港衛生署仿單中的警語與禁忌症資料，完成安全性篩選
- 補齊 Nintedanib 的作用機轉資料
- 搜尋 Nintedanib 用於 DFSP 的前臨床或病例報告，並與 Imatinib 比較（含 Imatinib 抗藥或不耐受族群的潛在定位）
- 評估是否有必要設計早期（Phase 2）探索性試驗

**其他預測適應症備註：** 排名 2–10 的預測（如脂肪肉瘤、纖維肉瘤、肌萎縮性側索硬化症等）皆為 L5，僅有模型預測而無試驗或文獻，其中部分（如軸向脊椎干骺端發育不良、ALS 相關項目）在機轉上缺乏明確關聯，建議皆維持 Hold。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Nintedanib Capsules, 100 Mg And 150 Mg (nintedanib) prescribing information, EXELAN PHARMACEUTICALS INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=60d8104e-cb6c-4f4f-8159-95ed57346ffa) |
| 2026-12-01 | 「兩張皆單方、有效」→「上表所列皆為單方」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

