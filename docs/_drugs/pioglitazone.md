---
layout: default
title: Pioglitazone
parent: 僅模型預測 (L5)
nav_order: 701
evidence_level: L5
indication_count: 9
monitor_inn: "PIOGLITAZONE"
predicted_indications: ["opsismodysplasia", "classic stiff person syndrome", "focal stiff limb syndrome", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy", "pancreatic agenesis"]
last_modified_at: 2026-11-24
description: "Pioglitazone：預測新適應症為Opsismodysplasia（骨發育不良症）（證據等級 L5）。原適應症：第二型糖尿病"
---

# Pioglitazone
{: .fs-9 }

證據等級: **L5** | 預測適應症: **9** 個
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

## Pioglitazone：從第二型糖尿病到類脂肪營養不良與罕見疾病（預測首位：Opsismodysplasia）
{: .text-alpha }

## 一句話總結

Pioglitazone 是 PPAR-gamma 促效劑（胰島素增敏劑），在知識圖譜中記錄的用途為第二型糖尿病。
TxGNN 模型預測它可能對**骨發育不良症 (Opsismodysplasia)** 有效，但目前**沒有任何臨床試驗或直接研究該疾病的文獻**，僅屬模型預測（證據等級 L5）。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 第二型糖尿病（知識圖譜中記錄的關聯；本次整理的香港許可證資料未載明核准適應症文字） |
| 預測新適應症 | Opsismodysplasia（骨發育不良症） |
| TxGNN 預測分數 | 0.9959 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 23 張／共 23 張） |
| 許可證數 | 23 張（有效 23 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Pioglitazone 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「ACTOS是一種thiazolidinedione類藥物，其作用機轉有賴於胰島素的存在。ACTOS可降低周邊及肝臟的胰島素阻抗，從而增加胰島素依賴性葡萄糖處置，並減少肝臟葡萄糖輸出。[…] Pioglitazone並非胰島素促泌劑。」英文原文："ACTOS is a thiazolidinedione that depends on the presence of insulin for its mechanism of action. ACTOS decreases insulin resistance in the periphery and in the liver resulting in increased insulin-dependent glucose disposal and decreased hepatic glucose output. […] Pioglitazone is not an insulin secretagogue."（[DailyMed: Actos (pioglitazone) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d2ddc491-88a9-4063-9150-443b4fa4330c)，版本日期 2025-03-28；查閱日期 2026-11-19）。已知 Pioglitazone 屬於 thiazolidinedione 類，為 PPAR-gamma 促效劑，可提升胰島素敏感性。

Opsismodysplasia 是由 INPPL1 突變（SHIP2 缺陷）引起的罕見骨骼發育不良，會影響 PI3K/AKT 與胰島素訊號。此與 Pioglitazone 之間的連結僅屬推測，分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病間學到的相似性，並非生物學證據。此外，thiazolidinedione 可能降低骨形成、增加骨折風險，用於骨骼疾病存在潛在安全疑慮。

其他排名較前的預測包括：

| 排名 | 預測疾病 | 分數 | 說明 |
|------|---------|------|------|
| 2 | 典型僵人症候群 (Classic stiff person syndrome) | 0.9950 | 可能因與糖尿病、自體免疫共病而被關聯；僅有理論上的 PPAR-gamma 抗發炎機轉 |
| 3 | 局部僵硬肢症候群 (Focal stiff limb syndrome) | 0.9950 | 與僵人症候群分數相同，應是疾病相似性傳遞 |
| 4 | 硫胺素反應性功能障礙症候群 | 0.9948 | 以硫胺素補充為既定療法 |
| 5–8 | 各類局部脂肪營養不良 | 0.9918–0.9930 | PPAR-gamma 促進脂肪細胞分化有理論依據，但局部病灶使用全身性治療的益處存疑 |
| 9 | 胰臟發育不全 (Pancreatic agenesis) | 0.9918 | Pioglitazone 需有內源性胰島素才有效，機轉上不太可能有益 |

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

首位預測（Opsismodysplasia）目前無相關文獻。
以下 7 篇為排名第 9 之胰臟發育不全所檢索到的文獻，內容均涉及第二型糖尿病、thiazolidinedione 或 PPAR 促效劑，並未直接研究該疾病，僅供背景參考：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [16644631](https://pubmed.ncbi.nlm.nih.gov/16644631/) | 2006 | RCT | Diabetes Care | Muraglitazar 與 Pioglitazone 對照，用於二甲雙胍控制不佳的第二型糖尿病，改善血糖與血脂 |
| [22068250](https://pubmed.ncbi.nlm.nih.gov/22068250/) | 2012 | Review | Endocr Pract | 針對胰島素阻抗與 β 細胞功能障礙治療糖尿病前期 |
| [20859539](https://pubmed.ncbi.nlm.nih.gov/20859539/) | 2010 | Review | Vasc Health Risk Manag | Pioglitazone 與 alogliptin 合併治療第二型糖尿病 |
| [23680744](https://pubmed.ncbi.nlm.nih.gov/23680744/) | 2013 | Review | Hosp Pract | Thiazolidinedione 的多重效應，包含保護 β 細胞功能 |
| [15892654](https://pubmed.ncbi.nlm.nih.gov/15892654/) | 2005 | Review | Curr Mol Med | PPAR-gamma 促效劑的臨床意義 |
| [15832493](https://pubmed.ncbi.nlm.nih.gov/15832493/) | 2002 | Review | Treat Endocrinol | Rosiglitazone 用於第二型糖尿病 |
| [12149047](https://pubmed.ncbi.nlm.nih.gov/12149047/) | 2002 | Review | Drugs | Rosiglitazone 用於第二型糖尿病的回顧 |

<!-- review:begin hk-lt-20261225-pioglitazone-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Pioglitazone 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00745225](https://clinicaltrials.gov/study/NCT00745225) | Peroxisome Proliferator-Activated Receptor-Gamma Activation in Peritoneal Dialysis Patients | Phase 4 | Completed | 160 | Queen Mary Hospital, Tung Wah Hospital | 2006-02 – 2014-12 |
| [NCT00839527](https://clinicaltrials.gov/study/NCT00839527) | A Study to Determine the Safety and Efficacy of Albiglutide in Subjects With Type 2 Diabetes | Phase 3 | Completed | 685 | GSK Investigational Site | 2009-02 – 2013-04 |
| [NCT01289119](https://clinicaltrials.gov/study/NCT01289119) | Efficacy and Safety of Alogliptin in Participants With Type 2 Diabetes | Phase 3 | Completed | 506 | Hong Kong | 2010-12 – 2011-12 |
| [NCT01043029](https://clinicaltrials.gov/study/NCT01043029) | A Study of Aleglitazar in Type 2 Diabetes Patients With Moderate Renal Impairment | Phase 2 | Completed | 302 | Hong Kong · Tuenmen | 2010-05 – 2012-07 |
| [NCT00745914](https://clinicaltrials.gov/study/NCT00745914) | Peroxisome Proliferator-Activated Receptor-gamma (PPAR-gamma) Agonist in Diabetic End-Stage Renal Disease Patients | N/A | Completed | 22 | Queen Mary Hospital and Tung Wah Hospital · Queen Mary Hospital, Tung Wah Hospital | 2008-09 – 2013-12 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 5 項，表中列出 5 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-pioglitazone-1 -->

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。以下列出 5 張：

<!-- review:begin hk-lic-20261117-pioglitazone-1 -->

> **查核更正（2026-11-24）**：原文為「目前整理到至少 20 張單一成分許可證（清單可能不完整），皆為有效狀態。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-pioglitazone-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-57967 | ZOLID TAB 45MG | 單一成分 | CHARIOT PHARMA LIMITED | 有效 |
| HK-47884 | ACTOS TAB 30MG | 單一成分 | SYNMOSA BIOPHARMA (HONG KONG) COMPANY LIMITED | 有效 |
| HK-47882 | ACTOS TAB 15MG | 單一成分 | SYNMOSA BIOPHARMA (HONG KONG) COMPANY LIMITED | 有效 |
| HK-58692 | APO-PIOGLITAZONE TAB 30MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-56745 | GLITTER-15 TAB 15MG | 單一成分 | UNIPHARM (HONG KONG) LIMITED | 有效 |

上表列出其中 5 張（共 23 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-pioglitazone-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Pioglitazone 在資料中有 23 項註冊，其中 23 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | pioglitazone (as hydrochloride) | 20 |
| 有效成分組合（註冊名單原文） | alogliptin (as benzoate); pioglitazone (as hydrochloride) | 2 |
| 有效成分組合（註冊名單原文） | metformin hydrochloride; pioglitazone (as hydrochloride) | 1 |
| 註冊證持有商 | SYNMOSA BIOPHARMA (HONG KONG) COMPANY LIMITED | 6 |
| 註冊證持有商 | CHARIOT PHARMA LIMITED | 3 |
| 註冊證持有商 | HIND WING CO LTD | 2 |
| 註冊證持有商 | UNIPHARM (HONG KONG) LIMITED | 2 |
| 註冊證持有商 | JULIUS CHEN & COMPANY (HK) LIMITED | 2 |
| 註冊證持有商 | 其餘 5 項 | 8 |
| 製劑類別 | 單一成分 | 20 |
| 製劑類別 | 複方 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 23 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-pioglitazone-1 -->

## 安全性考量

- **知識圖譜中記錄的禁忌關聯（非仿單內容）**：腎臟疾病、肝臟疾病、膽囊疾病、充血性心衰竭、腎上腺皮質功能不全 (Addison 病)、多種腦下垂體功能不全與低促性腺激素性性腺功能低下等。
- **藥物交互作用**：共檢索到 100 筆，以下為部分範例。
  - 中度：Abiraterone、Phenylephrine、Acetazolamide、Formoterol、Pseudoephedrine、Epinephrine、Hydrocortisone、Salbutamol、Ethanol、Hydrochlorothiazide、Alpelisib
  - 輕度：Nifedipine、Ethinylestradiol、Lipoic acid、Amcinonide

其餘警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 所有預測均無臨床試驗或直接針對該疾病的文獻支持，僅為 TxGNN 模型（深度學習）的預測，可能反映模型從相關疾病間學到的相似性，並非生物學證據（L5）。
- 首位預測的骨骼疾病還有骨質安全疑慮；胰臟發育不全在機轉上也不合理。

**若要推進需要：**
- 補充作用機轉資料與香港仿單的警語、禁忌。
- 優先評估機轉較合理的方向（如脂肪營養不良類），先做系統性文獻回顧與病例資料蒐集。
- 針對首位預測，進行 INPPL1/SHIP2 與 PPAR-gamma 的前臨床機轉研究，並評估骨骼安全性。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「目前整理到至少 20 張單一成分許可證（清單可能不完整），皆為有效狀態。」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Actos (pioglitazone) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d2ddc491-88a9-4063-9150-443b4fa4330c) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 23 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 5 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

