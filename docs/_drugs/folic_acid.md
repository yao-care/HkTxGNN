---
layout: default
title: Folic Acid
parent: 僅模型預測 (L5)
nav_order: 398
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "FOLIC ACID"
predicted_indications: ["biotin metabolic disease"]
description: "Folic Acid：預測新適應症為生物素代謝疾病 (biotin metabolic disease)（證據等級 L5）。香港藥劑製品註冊：11 張（有效 11 張）"
---

# Folic Acid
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

## Folic Acid: 生物素代謝疾病 (biotin metabolic disease)
{: .text-alpha }

## 一句話總結

Folic Acid（葉酸）是維生素 B9，原本用於治療維生素缺乏症及各類貧血（如葉酸缺乏性貧血、缺鐵性貧血）。
TxGNN 模型預測它可能對**生物素代謝疾病 (Biotin Metabolic Disease)** 有效，
但目前**沒有臨床試驗**，僅有 **20 篇文獻**（多為維生素相關的綜述，並非直接驗證此用途），證據相當薄弱。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 生物素代謝疾病 (biotin metabolic disease) |
| TxGNN 預測分數 | 0.9949 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 11 張／共 11 張） |
| 許可證數 | 11 張（有效 11 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Folic Acid 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「葉酸作用於巨母紅血球性骨髓，使其轉為正母紅血球性骨髓。人體需由外源性葉酸來源以合成核蛋白及維持正常的紅血球生成。葉酸是四氫葉酸的前驅物，四氫葉酸在核酸的嘌呤及胸苷酸生物合成過程中，作為轉甲醯基反應的輔因子。」英文原文："Folic acid acts on megaloblastic bone marrow to produce a normoblastic marrow. In man, an exogenous source of folate is required for nucleoprotein synthesis and the maintenance of normal erythropoiesis. Folic acid is the precursor of tetrahydrofolic acid, which is involved as a cofactor for transformylation reactions in the biosynthesis of purines and thymidylates of nucleic acids."（[DailyMed: Quiofic (folic acid) prescribing information, Solubiomix, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b868b314-591d-458b-be82-2bcd0b73cce1)，版本日期 2026-10-05；查閱日期 2026-11-19）。已知葉酸是 B 族維生素，在體內作為一碳單位的載體，參與甲基化反應與核苷酸合成，因此可用於治療葉酸缺乏及相關貧血。

生物素（維生素 B7）是另一種獨立的 B 族維生素，作為羧化酶的輔因子。兩者的關聯主要在於同屬 B 族維生素代謝，以及「維生素反應性疾病」的概念層次。目前沒有已知的直接機轉路徑，顯示葉酸可以矯正生物素代謝缺陷（例如生物素酶缺乏症或全羧化酶合成酶缺乏症）。

TxGNN 模型（深度學習）給出的高分（0.9949）來自模型本身，可能反映模型從相關疾病之間學到的相似性，而非生物學證據。因此這項預測應視為假說，而非有實證支持的結論。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

下表列出較相關的文獻（均為綜述、世代研究或其他類型，無針對此預測的 RCT）：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [23622402](https://pubmed.ncbi.nlm.nih.gov/23622402/) | 2013 | Review | Handbook of Clinical Neurology | 回顧維生素反應性疾病，包括鈷胺素、葉酸、生物素等的缺乏與先天代謝異常 |
| [38203763](https://pubmed.ncbi.nlm.nih.gov/38203763/) | 2024 | Review | International Journal of Molecular Sciences | 探討維生素 B12 缺乏與神經系統，提及 B12、生物素與葉酸相關的代謝反應 |
| [41692080](https://pubmed.ncbi.nlm.nih.gov/41692080/) | 2026 | Review | Clinics in Dermatology | B 族維生素在皮膚科的角色，及其於細胞代謝與紅血球生成的功能 |
| [37123774](https://pubmed.ncbi.nlm.nih.gov/37123774/) | 2023 | Review | Cureus | 維生素與第 2 型糖尿病的關係，糖尿病患者的硫胺素、吡哆醇、生物素濃度較低 |
| [25388747](https://pubmed.ncbi.nlm.nih.gov/25388747/) | 2015 | Review | Endocrine, Metabolic & Immune Disorders Drug Targets | 評估個別或合併維生素與第 2 型糖尿病的關係 |
| [7027768](https://pubmed.ncbi.nlm.nih.gov/7027768/) | 1981 | Review | Acta Vitaminologica et Enzymologica | 回顧維生素與代謝疾病的關聯，包括吸收不良、代謝錯誤及維生素依賴症候群 |
| [14989256](https://pubmed.ncbi.nlm.nih.gov/14989256/) | 2004 | Review | Archives of Biochemistry and Biophysics | 微量營養素缺乏（含葉酸、B12、B6）可能造成 DNA 損傷，主張補充以優化代謝 |
| [38350491](https://pubmed.ncbi.nlm.nih.gov/38350491/) | 2025 | Cohort | Nutrition Reviews | 嚴重消瘦或營養性水腫兒童的微量營養素狀態 |
| [13199008](https://pubmed.ncbi.nlm.nih.gov/13199008/) | 1954 | 動物研究 | Biologica Latina | 大鼠實驗中誘發維生素 H（生物素）缺乏及生物素合併葉酸缺乏 |
| [16183151](https://pubmed.ncbi.nlm.nih.gov/16183151/) | 2006 | 動物研究 | International Journal of Cardiology | 葉酸可降低高同半胱胺酸血症大鼠主動脈的 VCAM-1 表現 |

---

<!-- review:begin hk-lt-20261225-folic_acid-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Folic Acid 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00806819](https://clinicaltrials.gov/study/NCT00806819) | Lume Lung 2 : BIBF 1120 Plus Pemetrexed Compared to Placebo Plus Pemetrexed in 2nd Line Nonsquamous NSCLC | Phase 3 | Completed | 718 | Boehringer Ingelheim Investigational Site | 2008-12 – 2015-12 |
| [NCT00097669](https://clinicaltrials.gov/study/NCT00097669) | VITATOPS: A Study of VITAmins TO Prevent Stroke | N/A | Completed | 8164 | Queen Mary Hospital · Prince of Wales Hospital | 1998-11 – 2009-06 |
| [NCT07377071](https://clinicaltrials.gov/study/NCT07377071) | Folate Treatment to Reduce Death Risk in the Year After Infection-Related Acute Kidney Injury | Early Phase 1 | Not Yet Recruiting | 382 | Queen Mary Hospital | 2026-04-01 – 2029-03-31 |
| [NCT07013136](https://clinicaltrials.gov/study/NCT07013136) | Feasibility Test of Folic Acid on Acute Kidney Injury | Early Phase 1 | Not Yet Recruiting | 90 | Queen Mary Hospital | 2025-10-01 – 2027-09-30 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 4 項，表中列出 4 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-folic_acid-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-61899 | FILICIN TABLETS 5MG | 單一成分 | JULIUS CHEN & COMPANY (HK) LIMITED | 有效 |
| HK-25293 | FOLIC ACID TAB 5MG | 單一成分 | CHRISTO PHARM LTD | 有效 |
| HK-11525 | FOLIC ACID TAB 5MG | 單一成分 | JEAN-MARIE PHARMACAL CO LTD | 有效 |
| HK-67727 | FOLDA TABLETS 5MG | 單一成分 | SB PHARMA LIMITED | 有效 |
| HK-51107 | FOLICIL TAB 5MG | 單一成分 | CNW FAR EAST LIMITED | 有效 |

上表列出其中 5 張（共 11 張）。

<!-- licenses:end -->

另有以下複方許可證（張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表）：HK-43342（FOLIFER TAB）、HK-36207（SOLUVIT N INJ）、HK-51439（FEROFORT TAB）、HK-56452（CERNEVIT FOR INJ）、HK-52479（AMINOLEBAN EN POWDER）、HK-54177（AMINOLEBAN ORAL POWDER）。

<!-- review:begin hk-lic-20261124b-folic_acid-1 -->

> **查核更正（2026-11-24）**：原文為「另有 6 張單方許可證（共 11 張，皆為有效）：」。已更正：依衞生署藥物辦公室註冊名單的成分欄，含本藥成分的許可證包括單一成分與複方製劑；原句的單一成分／複方說法或張數跟註冊名單不符（舊報告依證據包以「;;」切成分，每張都算成單方）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124b-folic_acid-1 -->

---

<!-- review:begin hk-lf-20261225-folic_acid-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Folic Acid 在資料中有 11 項註冊，其中 11 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | folic acid | 5 |
| 有效成分組合（註冊名單原文） | folic acid; iron (as ferrous sulfate) | 1 |
| 有效成分組合（註冊名單原文） | biotin; cyanocobalamin; folic acid; nicotinamide; pyridoxine hydrochloride; riboflavin sodium phosphate; sodium ascorbate; sodium pantothenate; thiamine nitrate | 1 |
| 有效成分組合（註冊名單原文） | ascorbic acid; calcium pantothenate; cyanocobalamin; docusate sodium; ferrous fumarate; folic acid; lysine hydrochloride; nicotinamide; pyridoxine hydrochloride; riboflavin; thiamine hydrochloride | 1 |
| 有效成分組合（註冊名單原文） | ascorbic acid; biotin; cocarboxylase tetrahydrate; colecalciferol; cyanocobalamin; folic acid; glycine; glycocholic acid; nicotinamide; pantothenic acid; pyridoxine hydrochloride; retinol (as palmitate); riboflavin; soya phosphatides; vitamin E (as dl-alpha tocopherol) | 1 |
| 有效成分組合（註冊名單原文） | arginine hydrochloride; biotin; bisbentiamine; calcium glycerophosphate; calcium pantothenate; choline bitartrate; copper sulfate; cyanocobalamin; dextrin; ergocalciferol; folic acid; gelatin hydrolysate; histidine hydrochloride; isoleucine; leucine; lysine hydrochloride; magnesium sulfate; manganese sulfate; nicotinamide; phytomenadione; potassium chloride; potassium iodide; pyridoxine hydrochloride; riboflavin; rice bran oil; sodium ascorbate; sodium dihydrogen phosphate dihydrate; sodium ferrous citrate; threonine; tryptophan; valine; vitamin A; vitamin E (as tocoferil acetate); zinc sulfate | 1 |
| 有效成分組合（註冊名單原文） | 其餘 1 項 | 1 |
| 註冊證持有商 | CNW FAR EAST LIMITED | 2 |
| 註冊證持有商 | OTSUKA PHARMACEUTICAL (H.K.) LIMITED | 2 |
| 註冊證持有商 | JULIUS CHEN & COMPANY (HK) LIMITED | 1 |
| 註冊證持有商 | CHRISTO PHARM LTD | 1 |
| 註冊證持有商 | JEAN-MARIE PHARMACAL CO LTD | 1 |
| 註冊證持有商 | 其餘 4 項 | 4 |
| 製劑類別 | 複方 | 6 |
| 製劑類別 | 單一成分 | 5 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 11 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-folic_acid-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（非仿單內容，僅供參考）：腎臟病、糖尿病、糖尿病酮酸中毒、消化性潰瘍、發炎性腸道疾病、潰瘍性結腸炎、鐮刀型貧血、溶血性貧血、遺傳性血色素沉著症、威爾森氏症、腎結石、高鈣血症、副甲狀腺機能亢進、結節病、雙相情緒障礙等，共 30 項。這些資料來自圖譜推論，臨床意義需對照正式仿單確認。
- **藥物交互作用**：資料庫共記載 100 筆。其中被列為中度的有 Pancrelipase；輕度的有 Sulfasalazine。其餘多數（如 Metformin、Omeprazole、Pantoprazole、Prednisone、Simvastatin 等）等級為未知。

其餘警語與禁忌的仿單資料目前缺乏，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測僅來自模型推論（L5），沒有任何臨床試驗，文獻也未直接支持葉酸治療生物素代謝疾病，機轉上亦無明確連結。
- 高分來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病相似性，不宜視為療效證據。

**若要推進需要：**
- 釐清葉酸與生物素代謝缺陷（如生物素酶缺乏症、全羧化酶合成酶缺乏症）之間是否存在可驗證的機轉路徑
- 補充葉酸的作用機轉資料
- 取得香港衛生署核准的仿單，確認適應症、警語與禁忌
- 進行針對性的文獻回顧或前臨床研究，再評估是否值得啟動臨床研究

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Quiofic (folic acid) prescribing information, Solubiomix, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b868b314-591d-458b-be82-2bcd0b73cce1) |
| 2026-11-24 | 「另有 6 張單方許可證（共 11 張，皆為有效）：」→「另有以下複方許可證（張數與有效張數見本頁快速總覽」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 11 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 4 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

