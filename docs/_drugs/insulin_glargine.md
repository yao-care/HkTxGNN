---
layout: default
title: Insulin Glargine
parent: 僅模型預測 (L5)
nav_order: 472
evidence_level: L5
indication_count: 10
monitor_inn: "INSULIN GLARGINE"
predicted_indications: ["autoimmune oophoritis", "thiamine-responsive dysfunction syndrome", "focal stiff limb syndrome", "classic stiff person syndrome", "opsismodysplasia", "pancreatic agenesis", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy"]
last_modified_at: 2026-11-24
description: "Insulin Glargine：預測新適應症為自體免疫性卵巢炎 (Autoimmune Oophoritis)（證據等級 L5）。原適應症：第 2 型糖尿病、第 1 型糖尿病、糖尿病酮酸中毒"
---

# Insulin Glargine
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

## Insulin Glargine：從糖尿病到自體免疫性卵巢炎
{: .text-alpha }

## 一句話總結

Insulin Glargine（甘精胰島素）是長效基礎胰島素類似物，在知識圖譜中記錄的原有用途為第 1 型與第 2 型糖尿病及糖尿病酮酸中毒。
TxGNN 模型預測排名第一的新適應症為**自體免疫性卵巢炎 (Autoimmune Oophoritis)**，但目前**沒有任何臨床試驗或文獻**支持，僅屬模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 第 2 型糖尿病、第 1 型糖尿病、糖尿病酮酸中毒（知識圖譜記錄的關聯；香港許可證資料未載明核准適應症文字） |
| 預測新適應症 | 自體免疫性卵巢炎 (Autoimmune Oophoritis) |
| TxGNN 預測分數 | 0.9988 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 6 張／共 8 張） |
| 許可證數 | 8 張（有效 6 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Insulin Glargine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「胰島素（包括甘精胰島素產品）的主要作用是調節葡萄糖代謝。胰島素及其類似物通過刺激周邊組織（尤其是骨骼肌和脂肪）攝取葡萄糖，以及抑制肝臟葡萄糖生成，從而降低血糖。」英文原文："The primary activity of insulin, including insulin glargine products, is regulation of glucose metabolism. Insulin and its analogs lower blood glucose by stimulating peripheral glucose uptake, especially by skeletal muscle and fat, and by inhibiting hepatic glucose production."（[DailyMed: Langlara (insulin glargine-aldy) prescribing information, Lanexa Biologics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5328761e-59d3-ca7a-e063-6394a90ae810)，版本日期 2026-10-15；查閱日期 2026-11-19）。已知甘精胰島素是長效基礎胰島素類似物，作用於胰島素受體，用於控制血糖。

自體免疫性卵巢炎是免疫介導的卵巢疾患。目前無法建立兩者之間的直接機轉關聯。模型的高分來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，例如自體免疫多內分泌症候群等共同的自體免疫內分泌關聯，而非生物學證據。

因此這個預測應視為假說層級的訊號，不宜解讀為有治療合理性。

**其他預測適應症摘要（前 10 名皆為 L5，唯一例外見下）：**

| 排名 | 疾病 | 分數 | 說明 |
|------|------|------|------|
| 2 | 硫胺素反應性功能障礙症候群 | 0.9961 | 糖尿病為其症狀之一，胰島素僅是症狀性血糖處置，並非真正的再利用 |
| 3 | 局部僵硬肢症候群 | 0.9960 | 與抗 GAD 自體免疫及第 1 型糖尿病共病有關，胰島素不處理神經病變 |
| 4 | 典型僵人症候群 | 0.9960 | 同上 |
| 5 | 類骨發育不良 (Opsismodysplasia) | 0.9959 | INPPL1 參與胰島素訊號，僅屬推測性連結 |
| 6 | 胰臟發育不全 | 0.9943 | 胰島素替代合理，但屬荷爾蒙補充而非新用途 |
| 7 | 藥物引起的局部脂肪營養不良 | 0.9942 | 為注射胰島素的已知不良反應，屬安全訊號而非適應症 |
| 8–10 | 離心性、壓力性、特發性局部脂肪營養不良 | 0.9938–0.9934 | 無機轉依據，注射胰島素反而可能造成局部脂肪萎縮 |

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

針對排名第一的自體免疫性卵巢炎，目前無相關文獻。

作為參考，排名第 6 的胰臟發育不全有 4 篇間接文獻，但均未直接研究該疾病：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [12150359](https://pubmed.ncbi.nlm.nih.gov/12150359/) | 2002 | Review | J Am Pharm Assoc | 回顧第 2 型糖尿病的胰島素治療與起始實務 |
| [19322513](https://pubmed.ncbi.nlm.nih.gov/19322513/) | 2009 | Review | Acta Diabetol | 內分泌疾病相關的續發性糖尿病與新治療方式 |
| [32871938](https://pubmed.ncbi.nlm.nih.gov/32871938/) | 2020 | Case report | Medicine | MODY5 病例以 GLP-1 受體促效劑治療 |
| [25818213](https://pubmed.ncbi.nlm.nih.gov/25818213/) | 2015 | 世代研究（獸醫） | J Vet Intern Med | 糖尿病貓的血清胰臟酵素與超音波追蹤 |

---

<!-- review:begin hk-lt-20261225-insulin_glargine-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Insulin Glargine 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00751114](https://clinicaltrials.gov/study/NCT00751114) | Evaluation of Insulin Glargine Versus Sitagliptin in Insulin-naive Patients | Phase 4 | Completed | 515 | Sanofi-Aventis Administrative Office | 2008-11 – 2011-07 |
| [NCT03760991](https://clinicaltrials.gov/study/NCT03760991) | Evaluation of the Efficacy and Safety of Insulin Glargine 300 U/mL in Patients With Type 2 Diabetes Mellitus Uncontrolled on Other Kinds of Insulin | Phase 4 | Completed | 372 | investigational site HONG KONG | 2018-12-18 – 2020-09-23 |
| [NCT01269996](https://clinicaltrials.gov/study/NCT01269996) | JanUmet Before Insulin Lantus In Eastern Population Evaluation Program (JUBILEE) In Type 2 Diabetic Patients | Phase 4 | Completed | 71 | Department of Medicine & Therapeutics, Prince of Wales Hospital, The Chinese University of Hong Kong | 2011-05 – 2015-02 |
| [NCT03389490](https://clinicaltrials.gov/study/NCT03389490) | Toujeo Versus NPH Self-titration Study | Phase 4 | Completed | 50 | Prince of Wales Hospital | 2018-01-01 – 2020-05-01 |
| [NCT00755287](https://clinicaltrials.gov/study/NCT00755287) | A Study of the Safety, Tolerability and Effect on Glycemic Control of Taspoglutide Versus Insulin Glargine in Insulin Naive Type 2 Diabetic Patients I… | Phase 3 | Completed | 1072 | Hong Kong | 2008-11 – 2010-12 |
| [NCT00972283](https://clinicaltrials.gov/study/NCT00972283) | Comparison of NN1250 With Insulin Glargine Plus Insulin Aspart With/Without Metformin and With/Without Pioglitazone in Type 2 Diabetes | Phase 3 | Completed | 1006 | Novo Nordisk Investigational Site | 2009-09-01 – 2010-10-28 |
| [NCT00976391](https://clinicaltrials.gov/study/NCT00976391) | A Study to Determine the Safety and Efficacy of Albiglutide Administered in Combination With Insulin Glargine | Phase 3 | Completed | 586 | GSK Investigational Site | 2009-09 – 2012-05 |
| [NCT01059799](https://clinicaltrials.gov/study/NCT01059799) | Comparison of NN1250 Versus Insulin Glargine in Subjects With Type 2 Diabetes | Phase 3 | Completed | 435 | Novo Nordisk Investigational Site | 2010-02-01 – 2010-12-16 |
| [NCT01051011](https://clinicaltrials.gov/study/NCT01051011) | A Study to Compare Taspoglutide and Insulin Glargine in Insulin-Naïve Patients With Type 2 Diabetes Mellitus Inadequately Controlled on Metformin and… | Phase 3 | Terminated | 370 | Hong Kong | 2010-01 – 2010-12 |
| [NCT00851903](https://clinicaltrials.gov/study/NCT00851903) | Evaluation of Insulin Glargine in Combination With Sitagliptin in Type 2 Diabetes Patients: EASIE Extension Trial | Phase 3 | Completed | 112 | Sanofi-Aventis Administrative Office | 2009-06 – 2011-09 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 10 項，表中列出 10 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-insulin_glargine-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-56520 | LANTUS SOLOSTAR PRE-FILLED PEN INJ 100 UNITS/ML | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |
| HK-64661 | TOUJEO 300 UNITS/ML SOLUTION FOR INJECTION IN PRE-FILLED PEN 450 UNITS/1.5ML | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |
| HK-65078 | BASAGLAR KWIKPEN SOLUTION FOR INJECTION IN A PRE-FILLED PEN 300 UNITS/3ML | 單一成分 | ELI LILLY ASIA, INC. | 已註銷 |
| HK-65079 | BASAGLAR SOLUTION FOR INJECTION IN A CARTRIDGE 300 UNITS/3ML | 單一成分 | ELI LILLY ASIA, INC. | 已註銷 |
| HK-50530 | LANTUS INJ 100 UNITS/ML | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 8 張）。

<!-- licenses:end -->

香港含本藥成分的許可證包括單一成分與複方製劑（HK-65078、HK-65079 已註銷；張數見本頁快速總覽與「香港上市資訊」的許可證表），以上列出其中部分。

<!-- review:begin hk-lic-20261117-insulin_glargine-1 -->

> **查核更正（2026-11-24）**：原文為「共 7 張有效許可證，以上列出前 5 張。」。已更正：HK-65078、HK-65079 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。 已更正：衞生署藥物辦公室註冊藥劑製品名單（2026-11-13 版）另有 HK-69009 屬於本藥的現行註冊（2026-03 版名單之後新增），原本沒有收進本頁資料（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-insulin_glargine-1 -->

---

<!-- review:begin hk-lf-20261225-insulin_glargine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Insulin Glargine 在資料中有 8 項註冊，其中 6 項仍在現行名單，2 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | insulin glargine | 4 |
| 有效成分組合（註冊名單原文） | insulin glargine; lixisenatide | 2 |
| 註冊證持有商 | SANOFI HONG KONG LIMITED | 5 |
| 註冊證持有商 | PRIMEDICA LIMITED | 1 |
| 製劑類別 | 單一成分 | 4 |
| 製劑類別 | 複方 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 6 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-insulin_glargine-1 -->

## 安全性考量

- **藥物交互作用**：已查得 100 筆交互作用紀錄，以下為部分中度項目：
  - 擬交感神經藥物：Phenylephrine、Pseudoephedrine、Epinephrine、Salbutamol、Formoterol
  - 乙型阻斷劑：Acebutolol
  - 其他降血糖藥：Metformin、Pioglitazone、Alogliptin、Albiglutide
  - 其他：Hydrochlorothiazide、Acetazolamide、Doxycycline、Ethanol、Estradiol、Ethinylestradiol、Hydrocortisone、Alpelisib
  - 輕度項目例如外用 Hydrocortisone、外用 Alclometasone

其餘警語與禁忌症資料，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 排名第一的自體免疫性卵巢炎沒有任何臨床試驗或文獻，也沒有合理的機轉連結，屬 L5 等級的模型預測。
- 前 10 名預測多半反映共病關聯（如僵人症候群、糖尿病）或不良反應關聯（如局部脂肪營養不良），並非真正的新治療用途。

**若要推進需要：**
- 釐清胰島素受體訊號與卵巢自體免疫之間是否有任何生物學連結
- 針對自體免疫性卵巢炎的文獻與試驗系統性檢索
- 作用機轉資料與香港仿單的警語、禁忌症
- 若有興趣，可優先評估胰臟發育不全，但其屬荷爾蒙替代，且目前僅有間接文獻，並無直接研究該疾病的證據

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「共 7 張有效許可證，以上列出前 5 張。」→「香港含本藥成分的許可證包括單一成分與複方製劑（HK-6507」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Langlara (insulin glargine-aldy) prescribing information, Lanexa Biologics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5328761e-59d3-ca7a-e063-6394a90ae810) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 6 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 10 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

