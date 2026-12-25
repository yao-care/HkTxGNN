---
layout: default
title: Sunitinib
parent: 高證據等級 (L1-L2)
nav_order: 844
evidence_level: L2
indication_count: 5
monitor_inn: "SUNITINIB"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "dermatofibrosarcoma protuberans", "angiolipoma", "heart fibrosarcoma"]
last_modified_at: 2026-11-24
description: "Sunitinib：預測新適應症為脂肪肉瘤 (Liposarcoma)（證據等級 L2）。原適應症：知識圖譜中記錄的關聯為腎細胞癌、透明細胞腎癌、胃腸道基質瘤"
---

# Sunitinib
{: .fs-9 }

證據等級: **L2** | 預測適應症: **5** 個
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

## Sunitinib：從腎細胞癌到脂肪肉瘤
{: .text-alpha }

## 一句話總結

Sunitinib 是一種口服多標靶酪胺酸激酶抑制劑，知識圖譜中記錄的使用方向為腎細胞癌與胃腸道基質瘤。
TxGNN 模型預測它可能對**脂肪肉瘤 (Liposarcoma)** 有效。
目前有 **2 個軟組織肉瘤相關的 Phase 2 臨床試驗**，以及 **1 篇直接納入脂肪肉瘤的 Phase 2 研究**和 1 篇個案報告。但這些研究的脂肪肉瘤亞組結果有限。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜中記錄的關聯為腎細胞癌、透明細胞腎癌、胃腸道基質瘤（香港許可證資料未載明核准適應症文字） |
| 預測新適應症 | 脂肪肉瘤 (Liposarcoma) |
| TxGNN 預測分數 | 0.9987 |
| 證據等級 | L2 |
| 香港上市 | 上市中（有效許可證 6 張／共 6 張） |
| 許可證數 | 6 張（有效 6 張） |
| 建議決策 | Proceed with Guardrails |

## 為什麼這個預測合理？

Sunitinib 是多標靶受體酪胺酸激酶抑制劑，作用標的包括 VEGFR、PDGFR、KIT、FLT3 和 RET。根據美國 FDA 核准的 Sunitinib 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Sunitinib 是一種小分子藥物，可抑制多種受體酪胺酸激酶（RTK），其中部分與腫瘤生長、病理性血管新生及癌症轉移進展有關。」英文原文："Sunitinib is a small molecule that inhibits multiple receptor tyrosine kinases (RTKs), some of which are implicated in tumor growth, pathologic angiogenesis, and metastatic progression of cancer."（[DailyMed: Sutent (sunitinib malate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=43a4d7f8-48ae-4a63-9108-2fa8e3ea9d9c)，版本日期 2026-02-20；查閱日期 2026-11-19）。

抗血管新生與抑制 PDGFR 的活性，為軟組織肉瘤提供了合理的生物學基礎。不過脂肪肉瘤主要由 MDM2/CDK4 擴增驅動，與 sunitinib 的標靶並不直接相關，因此機轉上的連結屬於間接。

TxGNN 分數很高，但那是計算預測。實際支持來自對軟組織肉瘤的 Phase 2 研究，其中一項專門針對平滑肌肉瘤、脂肪肉瘤與惡性纖維組織細胞瘤三種亞型。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00474994](https://clinicaltrials.gov/study/NCT00474994) | Phase 2 | 完成 | 53 | 連續劑量 sunitinib 用於非 GIST 肉瘤；為單臂設計，脂肪肉瘤亞組結果未見於現有資料 |
| [NCT00400569](https://clinicaltrials.gov/study/NCT00400569) | Phase 2 | 完成 | 48 | sunitinib 用於轉移性或無法手術切除的軟組織肉瘤（納入脂肪肉瘤等亞型）；開放標籤，脂肪肉瘤的實際結果無法由現有資料判斷 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [21154746](https://pubmed.ncbi.nlm.nih.gov/21154746/) | 2011 | Phase 2 試驗 | Int J Cancer | sunitinib 用於復發或難治性軟組織肉瘤，聚焦平滑肌肉瘤、脂肪肉瘤與惡性纖維組織細胞瘤三種亞型 |
| [23482782](https://pubmed.ncbi.nlm.nih.gov/23482782/) | 2013 | 個案報告 | Anticancer Res | 一例重度前線治療後的轉移性脂肪肉瘤，sunitinib 帶來長期臨床獲益 |
| [24555529](https://pubmed.ncbi.nlm.nih.gov/24555529/) | 2014 | Review | Expert Rev Anticancer Ther | 成人軟組織肉瘤的新興療法 |
| [24712007](https://pubmed.ncbi.nlm.nih.gov/24712007/) | 2014 | Review | Magyar Onkologia | 依組織學亞型選擇軟組織肉瘤的藥物治療 |
| [22987955](https://pubmed.ncbi.nlm.nih.gov/22987955/) | 2012 | Review | Ann Oncol | 組織學導向與非組織學導向的軟組織肉瘤治療；trabectedin 對脂肪肉瘤有活性 |
| [38254762](https://pubmed.ncbi.nlm.nih.gov/38254762/) | 2024 | Review／分子分析 | Cancers | 脂肪肉瘤的基因、表觀遺傳與轉錄體變異，用於標靶治療選擇 |

<!-- review:begin hk-lt-20261225-sunitinib-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Sunitinib 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00699374](https://clinicaltrials.gov/study/NCT00699374) | Study Of Sunitinib Malate Versus Sorafenib In Patients With Inoperable Liver Cancer | Phase 3 | Terminated | 1075 | Pfizer Investigational Site | 2008-07 – 2011-12 |
| [NCT03768063](https://clinicaltrials.gov/study/NCT03768063) | A Study in Patients Previously Enrolled in a Genentech and/or F. Hoffmann-La Roche Ltd Sponsored Atezolizumab Study | Phase 3 | Active Not Recruiting | 1000 | Queen Mary Hospital | 2019-02-28 – 2028-07-05 |
| [NCT00457392](https://clinicaltrials.gov/study/NCT00457392) | A Study In Patients With Non-Small Cell Lung Cancer To Test If Erlotinib Plus SU011248 Is Better Than Erlotinib Alone | Phase 3 | Completed | 960 | Pfizer Investigational Site | 2007-07 – 2012-12 |
| [NCT00457691](https://clinicaltrials.gov/study/NCT00457691) | Study Of FOLFIRI Chemotherapy With Or Without Sunitinib In Patients With Metastatic Colorectal Cancer | Phase 3 | Completed | 768 | Pfizer Investigational Site | 2007-06 – 2010-03 |
| [NCT00373113](https://clinicaltrials.gov/study/NCT00373113) | A Clinical Trial Comparing Efficacy And Safety Of Sunitinib And Capecitabine | Phase 3 | Terminated | 482 | Pfizer Investigational Site | 2006-11 – 2011-06 |
| [NCT05208047](https://clinicaltrials.gov/study/NCT05208047) | (Peak) A Phase 3 Randomized Trial of Bezuclastinib (CGT9486)+Sunitinib vs. Sunitinib in Participants With Gastrointestinal Stromal Tumors | Phase 3 | Recruiting | 482 | Humanity & Health Clinical Trial Centre · Hong Kong United Oncology Centre · Prince of Wales Hospital | 2022-04-14 – 2030-01 |
| [NCT05678673](https://clinicaltrials.gov/study/NCT05678673) | Study of XL092 + Nivolumab vs Sunitinib in Subjects With Advanced or Metastatic Non-Clear Cell Renal Cell Carcinoma | Phase 3 | Active Not Recruiting | 317 | Exelixis Clinical Site #124 · Exelixis Clinical Site #125 | 2023-01-01 – 2028-06-30 |
| [NCT05043090](https://clinicaltrials.gov/study/NCT05043090) | Savolitinib Plus Durvalumab Versus Sunitinib and Durvalumab Monotherapy in MET-Driven, Unresectable and Locally Advanced or Metastatic PRCC | Phase 3 | Active Not Recruiting | 148 | Research Site | 2021-10-28 – 2027-02-01 |
| [NCT00372567](https://clinicaltrials.gov/study/NCT00372567) | Safety And Effectiveness Of Daily Dosing With Sunitinib Or Imatinib In Patients With Gastrointestinal Stromal Tumors | Phase 3 | Terminated | 69 | Pfizer Investigational Site | 2007-06 – 2009-11 |
| [NCT03899155](https://clinicaltrials.gov/study/NCT03899155) | Pan Tumor Rollover Study | Phase 2 | Recruiting | 1500 | Queen Mary Hospital | 2019-08-09 – 2029-08-25 |
| [NCT00903175](https://clinicaltrials.gov/study/NCT00903175) | Efficacy and Safety Comparison of RAD001 Versus Sunitinib in the First-line and Second-line Treatment of Patients With Metastatic Renal Cell Carcinoma | Phase 2 | Completed | 471 | Novartis Investigative Site | 2009-10 – 2015-05 |
| [NCT00226811](https://clinicaltrials.gov/study/NCT00226811) | An International Phase 2 Study Of SU011248 In Patients With Advanced / Metastatic Gastric Cancer Failing Chemotherapy | Phase 2 | Completed | 78 | Pfizer Investigational Site | 2006-01 – 2008-05 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 14 項，表中列出 12 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-sunitinib-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-55406 | SUTENT CAP 12.5MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-55405 | SUTENT CAP 50MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-67681 | ALSUNI CAPSULES 12.5MG | 單一成分 | LOTUS PHARMACEUTICAL HK LIMITED | 有效 |
| HK-67682 | ALSUNI CAPSULES 50MG | 單一成分 | LOTUS PHARMACEUTICAL HK LIMITED | 有效 |
| HK-68626 | SUNITINIB CAPSULES 12.5MG | 單一成分 | CHEMILL PHARMA LIMITED | 有效 |

上表列出其中 5 張（共 6 張）。

<!-- licenses:end -->

上表未列的另有 HK-68627（SUNITINIB CAPSULES 50MG）；香港含本藥成分的許可證皆為單方製劑。

<!-- review:begin hk-lic-20261201s-sunitinib-1 -->

> **查核更正（2026-12-01）**：原文為「另有 1 張許可證（HK-68627，SUNITINIB CAPSULES 50MG）未列於上表，共 6 張，皆為單方且有效。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-sunitinib-1 -->

<!-- review:begin hk-lf-20261225-sunitinib-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Sunitinib 在資料中有 6 項註冊，其中 6 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | sunitinib (as malate) | 6 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 2 |
| 註冊證持有商 | LOTUS PHARMACEUTICAL HK LIMITED | 2 |
| 註冊證持有商 | CHEMILL PHARMA LIMITED | 2 |
| 製劑類別 | 單一成分 | 6 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 6 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-sunitinib-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（多標靶酪胺酸激酶抑制劑） |
| 骨髓抑制風險 | 請參考原廠仿單；知識圖譜記錄血小板低下與貧血為禁忌相關疾病 |
| 致吐性分級 | 請參考原廠仿單 |
| 監測項目 | 建議監測 CBC、肝功能、甲狀腺功能、心功能與 QT 間期、電解質 |
| 處置防護 | 請參考原廠仿單與院內抗腫瘤藥物處置規範 |

## 安全性考量

- **知識圖譜記錄的禁忌相關疾病**（非仿單文字）：長 QT 症候群、尖端扭轉型心室頻脈、肝衰竭與肝病、藥物性肝損傷、心臟衰竭、血小板低下、貧血、甲狀腺功能低下與亢進、腎上腺功能不全、胰臟炎、癲癇、後部可逆性腦病變症候群、高膽紅素血症（含 Gilbert 症候群）、膽囊疾病、缺鉀。
- **藥物交互作用**：共查到 100 筆，下列為部分。
  - 重大（Major）：Dolasetron。
  - 中度（Moderate）：Clarithromycin、Dexamethasone、Famotidine、Loperamide、Palonosetron、Glimepiride、Chlorpropamide 及多種胰島素。
  - 這些與 QT 延長、CYP3A4 代謝及血糖變化的風險有關，臨床使用時需審視並用藥物。

仿單的警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 有 1 篇直接納入脂肪肉瘤的 Phase 2 研究，以及 2 個已完成的軟組織肉瘤 Phase 2 試驗，證據等級為 L2。
- 但脂肪肉瘤亞組的療效資料有限，且機轉連結間接，因此只適合在嚴格控管下，以研究性或個別化方式推進。

**若要推進需要：**
- 取得上述試驗中脂肪肉瘤亞組的客觀緩解率與無惡化存活期等結果。
- 與目前脂肪肉瘤已建立的治療（如 trabectedin）比較。
- 取得香港許可證的核准適應症文字與仿單警語、禁忌。
- 制定心臟、肝臟、甲狀腺與血液學的安全性監測計畫，以及 QT 相關藥物交互作用的檢核流程。
- 補充 DrugBank 的作用機轉資料。

---

**其他預測適應症的簡要狀況**（參考）：
- 皮膚纖維肉瘤 (Dermatofibrosarcoma protuberans)：L3，有 imatinib 抗藥後使用的回顧性系列與個案報告，機轉（PDGFRB 活化）合理。
- 卵巢黏液性脂肪肉瘤、血管脂肪瘤、心臟纖維肉瘤：缺乏直接證據，建議暫緩。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Sutent (sunitinib malate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=43a4d7f8-48ae-4a63-9108-2fa8e3ea9d9c) |
| 2026-12-01 | 「共 6 張，皆單方且有效」→「皆為單方」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 6 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 12 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

