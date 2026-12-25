---
layout: default
title: Indacaterol
parent: 僅模型預測 (L5)
nav_order: 467
evidence_level: L5
indication_count: 10
monitor_inn: "INDACATEROL"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "headache disorder", "trigeminal autonomic cephalalgia", "paratenonitis", "calcific tendinitis", "hypertrichosis (disease)", "bronchial disease", "myositis", "anaphylaxis", "Ambras type hypertrichosis universalis congenita"]
last_modified_at: 2026-11-24
description: "Indacaterol：預測新適應症為腎因性抗利尿激素分泌不當症候群 (NSIAD)（證據等級 L5）。原適應症：許可證資料未載明"
---

# Indacaterol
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

## Indacaterol：從原適應症未載明到腎因性抗利尿激素分泌不當症候群
{: .text-alpha }

## 一句話總結

Indacaterol 是一種超長效 β2 腎上腺素受體促效劑（吸入劑），香港已有多張許可證，但本次整理的許可證資料未載明適應症文字。
TxGNN 模型預測它可能對**腎因性抗利尿激素分泌不當症候群 (NSIAD)** 有效，
但目前**沒有任何臨床試驗或文獻**支持，僅屬電腦模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 許可證資料未載明 |
| 預測新適應症 | 腎因性抗利尿激素分泌不當症候群 (NSIAD) |
| TxGNN 預測分數 | 0.9954 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 9 張／共 13 張） |
| 許可證數 | 13 張（有效 9 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Indacaterol 作用機轉（非官方翻譯）：「Beta-2 腎上腺素受體致效劑」。英文原文："Beta-2 adrenergic receptor agonist"（[ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842)，CC BY-SA 3.0；查閱日期 2026-12-01）。就藥理類別而言，indacaterol 屬於 β2 促效劑，經 β2 受體與 Gs 蛋白偶聯，提高細胞內 cAMP，使支氣管平滑肌放鬆。

NSIAD 是由血管加壓素 V2 受體 (AVPR2) 的功能獲得性突變所致，該受體同樣經 Gs 蛋白偶聯並走 cAMP 路徑。兩者雖共用 cAMP 訊號路徑，但這只是表面上的相似，並沒有已知的治療依據顯示 β2 促效可使 NSIAD 受益。

整體而言，這項高分預測目前只能視為電腦運算的假說，缺乏機轉與臨床上的支持。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin hk-lt-20261225-indacaterol-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Indacaterol 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT02418468](https://clinicaltrials.gov/study/NCT02418468) | Effects of Indacaterol in Symptomatic COPD Patients With Low Risk of Exacerbations | Phase 4 | Completed | 24 | Novartis Investigative Site | 2015-04-28 – 2016-04-19 |
| [NCT00794157](https://clinicaltrials.gov/study/NCT00794157) | Confirmatory Study of Indacaterol in Patients With Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Completed | 347 | Novartis Investigator Site | 2008-11 – 2009-10 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-indacaterol-1 -->

## 香港上市資訊

以下僅列出單方 indacaterol 產品（ONBREZ BREEZHALER 吸入粉末），這幾張許可證仍在註冊名單上，持有人為 NOVARTIS PHARMACEUTICALS (HK) LIMITED。許可證資料未載明核准適應症文字。

<!-- review:begin hk-lic-20261117-indacaterol-1 -->

> **查核更正（2026-11-17）**：原文為「），均為有效許可證，持有人為」。已更正：本頁另有含 indacaterol 的複方許可證已註銷，原句「均為有效」只指上列單方許可證，改寫以免誤解（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-indacaterol-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-67628 | ONBREZ BREEZHALER INHALATION POWDER 150MCG/CAPSULE | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-67725 | ONBREZ BREEZHALER INHALATION POWDER 300MCG/CAPSULE | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-60180 | ONBREZ BREEZHALER INHALATION POWDER 150 MCG/CAPSULE | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-60179 | ONBREZ BREEZHALER INHALATION POWDER 300 MCG/CAPSULE | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |

上表列出其中 4 張（共 13 張）。

<!-- licenses:end -->

另有 9 張許可證屬於含 indacaterol 的複方產品（ATECTURA、ULTIBRO、ENERZAIR 系列；其中 ATECTURA 3 張與 ENERZAIR 1 張已註銷）。複方許可證不能用來說明單方 indacaterol 的核准或上市情形，因此不在此列出。

<!-- review:begin hk-lic-20261117-indacaterol-2 -->

> **查核更正（2026-11-17）**：原文為「（ATECTURA、ULTIBRO、ENERZAIR 系列）。」。已更正：HK-67120、HK-67122、HK-67121、HK-67209 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-indacaterol-2 -->

<!-- review:begin hk-lf-20261225-indacaterol-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Indacaterol 在資料中有 13 項註冊，其中 9 項仍在現行名單，4 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | indacaterol (as maleate) | 4 |
| 有效成分組合（註冊名單原文） | indacaterol (as acetate); mometasone furoate | 3 |
| 有效成分組合（註冊名單原文） | glycopyrronium (as bromide); indacaterol (as maleate) | 1 |
| 有效成分組合（註冊名單原文） | glycopyrronium (as bromide); indacaterol (as acetate); mometasone furoate | 1 |
| 註冊證持有商 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 9 |
| 製劑類別 | 複方 | 5 |
| 製劑類別 | 單一成分 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 9 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-indacaterol-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯（非仿單內容）**：高血壓、長 QT 症候群（含家族性）、癲癇、高血糖、缺鉀、糖尿病、糖尿病酮酸中毒、心因性猝死、心臟傳導疾病、甲狀腺毒症／甲狀腺功能亢進、葛瑞夫茲氏病、冠狀動脈疾病。這些是模型知識圖譜中的關聯，不等同於正式仿單禁忌。
- **藥物交互作用**：資料庫共收錄 100 筆。多數為中度，例如 acarbose、famotidine、epinephrine、metformin、pioglitazone、canagliflozin、dapagliflozin、clarithromycin、isometheptene 等；皮質類固醇（hydrocortisone、dexamethasone、budesonide 等）及 aprepitant 為輕度。降血糖藥物與 epinephrine 的組合需特別留意。

主要警語及仿單禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測只有模型分數，沒有臨床試驗、文獻或合理的機轉依據，證據等級為 L5。
- 長效 β2 促效劑也有潛在的心血管與代謝風險，在缺乏任何療效證據下，不建議推進。

**若要推進需要：**
- 提出 β2 受體訊號與 AVPR2 功能亢進之間的機轉假說，並取得前臨床數據（細胞或動物模型）。
- 補齊 indacaterol 的作用機轉資料，以及香港仿單的警語與禁忌。
- 說明許可證核准適應症的來源資料。

**補充說明：**
同一份分析中，排名第 7 的預測「支氣管疾病」有多項氣喘相關的 Phase 2/3 試驗（例如 NCT01079130、NCT00529529、NCT02554786）及 RCT 文獻。但這大致是印證 indacaterol 本身作為支氣管擴張劑的既有類別用途，並非新的藥物再利用發現。若要評估此方向，應另行確認各地區的標示狀態，以及 LABA 不宜單方用於氣喘的類別警語。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-17 | 「），均為有效許可證，持有人為」→「），這幾張許可證仍在註冊名單上，持有人為」 | 更正 | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-11-17 | 「（ATECTURA、ULTIBRO、ENERZAIR 系列）。」→「（ATECTURA、ULTIBRO、ENERZAIR 系列；其中 ATECTUR」 | 更正 | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 9 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

