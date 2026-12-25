---
layout: default
title: Irinotecan
parent: 僅模型預測 (L5)
nav_order: 484
drugbank_id: DB00762
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "IRINOTECAN"
predicted_indications: ["female breast carcinoma"]
description: "Irinotecan：預測新適應症為女性乳癌 (female breast carcinoma)（證據等級 L5）。香港藥劑製品註冊：16 張（有效 16 張）"
---

# Irinotecan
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

## Irinotecan: 女性乳癌 (female breast carcinoma)
{: .text-alpha }

## 一句話總結

Irinotecan（伊立替康）是拓樸異構酶 I 抑制劑類的化療藥物，原本用於結腸癌轉移與胰腺癌。
TxGNN 模型預測它可能對**女性乳癌 (Female Breast Carcinoma)** 有效，
目前有 **9 個臨床試驗**和 **20 篇文獻**與此方向相關，但多數為間接證據（如 SN-38 抗體藥物複合體、混合實體瘤的早期試驗）。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 女性乳癌 (female breast carcinoma) |
| TxGNN 預測分數 | 0.9908 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 16 張／共 16 張） |
| 許可證數 | 16 張（有效 16 張） |
| 建議決策 | Hold（列為研究問題，待補強證據） |

---

## 為什麼這個預測合理？

Irinotecan 是 SN-38 的前驅藥物，SN-38 為拓樸異構酶 I 抑制劑，可造成 DNA 損傷並誘導快速分裂細胞凋亡。根據美國 FDA 核准的 Irinotecan 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Irinotecan是喜樹鹼的衍生物。喜樹鹼類藥物與拓撲異構酶I特異性相互作用；拓撲異構酶I通過誘導可逆的單鏈斷裂來釋放DNA的扭轉張力。Irinotecan及其活性代謝物SN-38與拓撲異構酶I-DNA複合物結合，阻止這些單鏈斷裂的重新連接。」英文原文："Irinotecan is a derivative of camptothecin. Camptothecins interact specifically with the enzyme topoisomerase I, which relieves torsional strain in DNA by inducing reversible single-strand breaks. Irinotecan and its active metabolite SN-38 bind to the topoisomerase I-DNA complex and prevent religation of these single-strand breaks."（[DailyMed: Camptosar (irinotecan hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e518dfc6-7e93-4fee-a66c-51e1ab71c056)，版本日期 2026-05-12；查閱日期 2026-11-19）。

間接證據來自 sacituzumab govitecan（抗 Trop-2 抗體連接 SN-38）。其 Phase III 試驗 TROPiCS-02 針對 HR+/HER2- 轉移性乳癌，顯示 SN-38 作為載荷在乳癌中具活性。但這**並不能證明 irinotecan 本身**對乳癌有效。

另有一篇 2003 年的文獻指出，irinotecan 與 mitomycin 在乳癌中單藥活性有限（marginal activity），但臨床前研究顯示兩者循序使用可能有協同作用。TxGNN 的高分是計算預測，不等同臨床證據。

---

## 臨床試驗證據

以下為與乳癌相關性較高的試驗（未列出相關性低、無實際資料者，如已撤回的 NCT05238831）：

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00083148](https://clinicaltrials.gov/study/NCT00083148) | Phase 1 | 完成 | 12 | Irinotecan 後接 capecitabine 用於晚期乳癌；直接針對目標疾病，但規模小，僅提供安全性與可行性資訊 |
| [NCT00031681](https://clinicaltrials.gov/study/NCT00031681) | Phase 1 | 完成 | 41 | UCN-01 併用 irinotecan，用於抗藥性實體瘤及三陰性乳癌；僅早期安全性資料 |
| [NCT00004095](https://clinicaltrials.gov/study/NCT00004095) | Phase 1 | 完成 | 38 | Irinotecan 併用 gemcitabine 於混合實體瘤；非乳癌特異 |
| [NCT03678883](https://clinicaltrials.gov/study/NCT03678883) | Phase 2 | 進行中（不招募） | 350 | 9-ING-41（GSK-3β 抑制劑）單用或併用化療；irinotecan 的乳癌貢獻不明確 |
| [NCT05453825](https://clinicaltrials.gov/study/NCT05453825) | Phase 2 | 未知 | 180 | Navicixizumab 單用或併用 paclitaxel/irinotecan，含三陰性乳癌組；irinotecan 非核心 |
| [NCT02419495](https://clinicaltrials.gov/study/NCT02419495) | Phase 1 | 終止 | 221 | Selinexor 併用多種標準化療；irinotecan 貢獻不明 |
| [NCT06840886](https://clinicaltrials.gov/study/NCT06840886) | Phase 1 | 招募中 | 426 | PHST001 於晚期實體瘤；irinotecan 角色不明 |
| [NCT06769425](https://clinicaltrials.gov/study/NCT06769425) | Phase 1 | 招募中 | 157 | HS-10502（PARP1 抑制劑）組合治療；irinotecan 角色不明 |

目前沒有已完成的 Phase 2/3 試驗直接評估 irinotecan 於乳癌的療效。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [32223649](https://pubmed.ncbi.nlm.nih.gov/32223649/) | 2020 | Phase III 試驗設計 | Future Oncology | TROPiCS-02：sacituzumab govitecan（SN-38 載荷）用於 HR+/HER2- 轉移性乳癌 |
| [25944802](https://pubmed.ncbi.nlm.nih.gov/25944802/) | 2015 | Phase 1 | Clin Cancer Res | Sacituzumab govitecan 首次人體試驗，用於多種轉移性實體瘤 |
| [41371050](https://pubmed.ncbi.nlm.nih.gov/41371050/) | 2026 | Phase 2 | Eur J Cancer | PHENOMENAL：脂質體 irinotecan 用於 HER2 陰性乳癌合併腦轉移（該脂質體劑型可穿越血腦屏障） |
| [40877204](https://pubmed.ncbi.nlm.nih.gov/40877204/) | 2025 | 臨床研究 | Cancer Reports | Etirinotecan pegol 用於肺癌或乳癌的活動性腦轉移 |
| [40749148](https://pubmed.ncbi.nlm.nih.gov/40749148/) | 2025 | 早期臨床 | J Clin Oncol | DEP-SN38 於晚期實體瘤的安全性、耐受性與初步療效 |
| [12800602](https://pubmed.ncbi.nlm.nih.gov/12800602/) | 2003 | 回顧 | Oncology (Williston Park) | Mitomycin 與 irinotecan 單藥於乳癌活性有限，但循序使用具臨床前協同作用 |
| [9726101](https://pubmed.ncbi.nlm.nih.gov/9726101/) | 1998 | 回顧 | Oncology (Williston Park) | Irinotecan 在淋巴瘤、白血病及乳癌、胰臟癌、卵巢癌、小細胞肺癌等的活性概述 |
| [26101915](https://pubmed.ncbi.nlm.nih.gov/26101915/) | 2015 | 臨床前 | Oncotarget | Trop-2 為 SN-38 抗體藥物複合體的新標靶 |
| [28558150](https://pubmed.ncbi.nlm.nih.gov/28558150/) | 2017 | 回顧／臨床前 | Cancer | Sacituzumab govitecan 於多種上皮癌的安全性與藥動學 |
| [40244130](https://pubmed.ncbi.nlm.nih.gov/40244130/) | 2025 | 臨床前 | Int J Mol Sci | PD-L1 標靶奈米粒子（含 SN38）用於三陰性乳癌模型 |

文獻中多數屬於間接證據：以 SN-38 為載荷的藥物，或其他劑型（脂質體、聚乙二醇化）的研究，並非傳統 irinotecan 本身。

---

<!-- review:begin hk-lt-20261225-irinotecan-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Irinotecan 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00063141](https://clinicaltrials.gov/study/NCT00063141) | Study of Irinotecan and Cetuximab Versus Irinotecan as Second-Line Treatment in Patients With Metastatic, EGFR-Positive Colorectal Cancer | Phase 3 | Completed | 1302 | ImClone Investigational Site | 2003-04 – 2007-10 |
| [NCT02753127](https://clinicaltrials.gov/study/NCT02753127) | A Study of Napabucasin (BBI-608) in Combination With FOLFIRI in Adult Patients With Previously Treated Metastatic Colorectal Cancer | Phase 3 | Completed | 1253 | Pamela Youde Nethersole Eastern Hospital · Queen Mary Hospital | 2016-06 – 2021-05-12 |
| [NCT00154102](https://clinicaltrials.gov/study/NCT00154102) | Cetuximab Combined With Irinotecan in First-line Therapy for Metastatic Colorectal Cancer (CRYSTAL) | Phase 3 | Completed | 1221 | Research Site | 2004-05 – 2011-03 |
| [NCT00457691](https://clinicaltrials.gov/study/NCT00457691) | Study Of FOLFIRI Chemotherapy With Or Without Sunitinib In Patients With Metastatic Colorectal Cancer | Phase 3 | Completed | 768 | Pfizer Investigational Site | 2007-06 – 2010-03 |
| [NCT06750094](https://clinicaltrials.gov/study/NCT06750094) | A Study of Amivantamab and FOLFIRI Versus Cetuximab/Bevacizumab and FOLFIRI in Participants With KRAS/NRAS and BRAF Wild-type Colorectal Cancer Who Ha… | Phase 3 | Recruiting | 700 | Queen Mary Hospital · Prince Of Wales Hospital | 2024-12-12 – 2029-04-13 |
| [NCT06346392](https://clinicaltrials.gov/study/NCT06346392) | AZD0901 Compared With Investigator's Choice of Therapy in Participants With Second- or Later-line Advanced or Metastatic Gastric or Gastroesophageal J… | Phase 3 | Active Not Recruiting | 594 | Research Site | 2024-03-04 – 2026-10-14 |
| [NCT03098030](https://clinicaltrials.gov/study/NCT03098030) | Dinutuximab and Irinotecan Versus Irinotecan to Treat Subjects With Relapsed or Refractory Small Cell Lung Cancer | Phase 2/3 | Completed | 483 | Princess Margaret Hospital · Queen Elizabeth Hospital · Queen Mary Hospital | 2017-06-01 – 2020-03-26 |
| [NCT06356311](https://clinicaltrials.gov/study/NCT06356311) | A Study to Evaluate Sacituzumab Tirumotecan (MK-2870) in Advanced/Metastatic Gastroesophageal Adenocarcinoma (MK-2870-015) | Phase 3 | Active Not Recruiting | 473 | Queen Mary Hospital ( Site 3100) · Prince of Wales Hospital ( Site 3102) · Queen Elizabeth Hospital ( Site 3101) | 2024-05-03 – 2027-05-06 |
| [NCT00143403](https://clinicaltrials.gov/study/NCT00143403) | Comparing Irinotecan and 5 FU/FA To 5-FU/FA After Resection Of Liver Metastases For Colorectal Cancer | Phase 3 | Completed | 321 | Pfizer Investigational Site | 2001-12 – 2009-09 |
| [NCT05330429](https://clinicaltrials.gov/study/NCT05330429) | Study of Magrolimab Given Together With FOLFIRI/Bevacizumab (BEV) in Participants With Previously Treated Advanced Inoperable Metastatic Colorectal Ca… | Phase 2 | Terminated | 77 | Hong Kong Integrated Oncology Centre · Queen Mary Hospital | 2022-07-08 – 2024-06-26 |
| [NCT00635323](https://clinicaltrials.gov/study/NCT00635323) | Safety And Efficacy Of Irinotecan Plus Capecitabine As First-Line Treatment In Asian Subjects With Hepatocellular Carcinoma | Phase 2 | Completed | 73 | Pfizer Investigational Site | 2002-11 – 2005-05 |
| [NCT01558869](https://clinicaltrials.gov/study/NCT01558869) | Xeloxiri as First-line Treatment in Patients With Advanced Unresectable Pancreatic Adenocarcinoma | Phase 2 | Completed | 37 | Queen Mary Hospital, The University of Hong Kong | 2012-04 – 2016-12 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 15 項，表中列出 12 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-irinotecan-1 -->

## 香港上市資訊

香港含本藥成分的許可證皆為單方注射濃縮液（張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表）。以下列出 5 張主要許可證，許可證資料中未提供劑型與核准適應症文字。

<!-- review:begin hk-lic-20261201s-irinotecan-1 -->

> **查核更正（2026-12-01）**：原文為「香港共有 16 張有效許可證，皆為單方注射濃縮液。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-irinotecan-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-42884 | CAMPTO CONC FOR INFUSION 20MG/ML | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-67985 | ONIVYDE PEGYLATED LIPOSOMAL CONCENTRATE FOR DISPERSION FOR INFUSION 43MG/10ML | 單一成分 | SERVIER HONG KONG LIMITED | 有效 |
| HK-65294 | DBL IRINOTECAN CONCENTRATE FOR SOLUTION FOR INFUSION 40MG/2ML | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-58691 | IRINOTESIN CONCENTRATE FOR INF 100MG/5ML | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-68057 | IRINOCAN 100 CONCENTRATE FOR SOLUTION FOR INFUSION 100MG/5ML | 單一成分 | JACOBSON MARKETING LIMITED | 有效 |

上表列出其中 5 張（共 16 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-irinotecan-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Irinotecan 在資料中有 16 項註冊，其中 16 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | irinotecan hydrochloride | 15 |
| 有效成分組合（註冊名單原文） | irinotecan (as sucrosofate) | 1 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 3 |
| 註冊證持有商 | JINDUN PHARMA (H.K.) LIMITED | 2 |
| 註冊證持有商 | JANCO HEALTHCARE LIMITED | 2 |
| 註冊證持有商 | CONTROLLED MEDICATIONS LIMITED | 2 |
| 註冊證持有商 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITED | 2 |
| 註冊證持有商 | 其餘 3 項 | 5 |
| 製劑類別 | 單一成分 | 16 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 16 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-irinotecan-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（拓樸異構酶 I 抑制劑） |
| 骨髓抑制風險 | 高（知識圖譜顯示與嗜中性白血球減少、血小板減少、貧血相關的禁忌關聯） |
| 致吐性分級 | 中度（依藥物類別判斷） |
| 監測項目 | CBC（含分類）、肝功能（含膽紅素）、腎功能、電解質、腹瀉狀況 |
| 處置防護 | 需依細胞毒性藥物處置規範操作 |

詳細警語與注意事項請參考原廠仿單。

---

## 安全性考量

- **知識圖譜標示的禁忌疾病關聯**（來自 TxGNN 知識圖譜，非仿單文字）：腎臟疾病、胰臟炎、肝臟疾病、膽囊疾病、血小板減少、嗜中性白血球減少、顆粒球缺乏症、貧血、腸阻塞、腸道阻塞、高膽紅素血症（含 Gilbert 症候群）、間質性肺病、腹瀉性疾病。
- **藥物交互作用**：資料庫共有 100 筆紀錄，以下為部分重點：
  - **重大 (Major)**：Clarithromycin
  - **中度 (Moderate)**：Aprepitant、Dexamethasone、Cimetidine、Miconazole、Eluxadoline、Metreleptin，以及多種瀉劑與滲透性藥物（Bisacodyl、Picosulfuric acid、Magnesium sulfate/citrate/hydroxide、Castor oil、Glycerin、Lactitol、Lactulose、Mannitol、Mineral oil、Phenolphthalein）
  - **輕微 (Minor)**：Levofloxacin

香港仿單的警語與禁忌資料尚未取得，請以原廠仿單為準。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 目前證據屬 L3：直接評估 irinotecan 於乳癌的試驗僅有小型 Phase 1，其餘多為 SN-38 載荷藥物或脂質體等不同劑型的間接證據。TxGNN 分數高（0.9908）屬計算預測，非臨床證據。
- 既有文獻甚至指出 irinotecan 在乳癌的單藥活性有限，且藥物本身的骨髓抑制與腹瀉風險較高，需要更強的直接證據。

**若要推進需要：**
- 取得香港仿單的警語、禁忌與核准適應症，完成安全性篩選
- 補充 DrugBank 的作用機轉資料
- 釐清脂質體 irinotecan（如 PHENOMENAL 研究）、etirinotecan pegol 等劑型的結果能否外推到一般 irinotecan 製劑
- 針對特定亞型（如三陰性乳癌、HER2 陰性合併腦轉移）設計或尋找 Phase 2 以上、直接使用 irinotecan 的試驗
- 評估 UGT1A1 基因型檢測（藥物基因體學）以管理毒性風險

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Camptosar (irinotecan hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e518dfc6-7e93-4fee-a66c-51e1ab71c056) |
| 2026-12-01 | 「16 張有效，皆單方注射濃縮液」→「皆為單方注射濃縮液」＋指向表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 16 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 12 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

