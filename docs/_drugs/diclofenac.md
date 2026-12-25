---
layout: default
title: Diclofenac
parent: 僅模型預測 (L5)
nav_order: 274
drugbank_id: DB00586
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-15
monitor_inn: "Diclofenac"
predicted_indications: ["hypotrichosis simplex of the scalp", "acromesomelic dysplasia, Hunter-Thompson type", "pseudoachondroplasia", "brachyolmia", "brachyolmia-amelogenesis imperfecta syndrome", "congenital hypotrichosis milia", "myosclerosis", "diffuse alopecia areata", "juvenile idiopathic arthritis", "WHIM syndrome"]
description: "Diclofenac：預測新適應症為頭皮單純性毛髮稀少症 (Hypotrichosis simplex of the scalp)（證據等級 L5）。香港藥劑製品註冊：204 張（有效 190 張）"
---

# Diclofenac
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

## Diclofenac: 頭皮單純性毛髮稀少症 (Hypotrichosis simplex of the scalp)（排名第 1，無證據）；另列出有文獻支持的幼年特發性關節炎 (hypotrichosis simplex of the scalp)
{: .text-alpha }

## 一句話總結

Diclofenac 是一種非類固醇消炎止痛藥（NSAID），原本用於類風濕性關節炎、僵直性脊椎炎、骨關節炎，以及光線性角化症等皮膚病變。
TxGNN 模型排名第一的預測是**頭皮單純性毛髮稀少症**，但該預測沒有任何證據支持。相對地，唯一有文獻支持的預測是**幼年特發性關節炎 (Juvenile Idiopathic Arthritis, JIA)**，目前有 **0 個臨床試驗**和 **14 篇文獻**，但多為較早期的小規模研究，且屬於既有 NSAID 用途的延伸，並非全新的再利用。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 頭皮單純性毛髮稀少症 (Hypotrichosis simplex of the scalp)（排名第 1，無證據）；另列出有文獻支持的幼年特發性關節炎 (hypotrichosis simplex of the scalp) |
| TxGNN 預測分數 | 0.9969 |
| 證據等級 | L5（排名第 1 的預測）；JIA 為 L3 |
| 香港上市 | 上市中（有效許可證 190 張／共 204 張） |
| 許可證數 | 204 張（有效 190 張） |
| 建議決策 | Hold（排名第 1 的預測）；JIA 列為研究問題 (Research Question) |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Diclofenac 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Diclofenac 具有止痛、抗發炎及解熱特性。Diclofenac 的作用機轉與其他 NSAIDs 一樣尚未完全明瞭，但涉及抑制環氧合酶（COX-1 及 COX-2）。」英文原文："Diclofenac has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of diclofenac, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)."（[DailyMed: Diclofenac Sodium Delayed Release (diclofenac sodium) prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bc99e6af-7050-4653-a681-5b252305a970)，版本日期 2026-09-24；查閱日期 2026-11-19）。根據已知資訊，Diclofenac 屬於 COX-1/COX-2 抑制劑類的 NSAID，透過抑制前列腺素合成來達到消炎與止痛效果。

**排名第 1 的預測（頭皮單純性毛髮稀少症）**：這是一種遺傳性掉髮疾病（如 CDSN、APCDD1、RPL21 變異），並非由前列腺素路徑驅動。目前找不到可信的機轉連結，高分來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病間相似性，而非生物學證據。

**其他排名前列的預測**：排名 2 至 8 與 10 的疾病（如 Hunter-Thompson 型肢中發育不良、假性軟骨發育不全、短軀幹症、肌硬化症、瀰漫性圓形禿、WHIM 症候群等）多為遺傳性或自體免疫疾病，同樣沒有合理的機轉連結，也沒有任何臨床試驗或文獻。

**幼年特發性關節炎 (JIA)**：這是唯一機轉上相符的預測。JIA 是發炎性關節炎，前列腺素介導的發炎與疼痛可用 NSAID 治療，與 Diclofenac 在類風濕性關節炎和僵直性脊椎炎的作用機轉相同。不過這屬於 NSAID 類別的症狀控制，並非新穎的再利用。現代 JIA 治療以 DMARD 和生物製劑為主，NSAID 為輔助角色。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

以下為 JIA 預測的文獻（依與 Diclofenac 的相關性及研究類型挑選）：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [3052965](https://pubmed.ncbi.nlm.nih.gov/3052965/) | 1988 | 交叉試驗 | Clin Exp Rheumatol | 28 名血清陰性幼年慢性關節炎兒童，單盲交叉比較 naproxen、diclofenac、tolmetin，為期 12 週 |
| [6361986](https://pubmed.ncbi.nlm.nih.gov/6361986/) | 1983 | 臨床研究 | Scand J Rheumatol | 以 Diclofenac 治療幼年類風濕性關節炎，並評估 2-7 歲兒童的藥動學 |
| [2235663](https://pubmed.ncbi.nlm.nih.gov/2235663/) | 1990 | 開放性非對照研究 | Pediatr Med Chir | 26 名 2-16 歲多關節型幼年慢性關節炎患者使用 Diclofenac 的臨床療效 |
| [10756785](https://pubmed.ncbi.nlm.nih.gov/10756785/) | 1997 | 比較研究／回顧 | Rev Med Chir Soc Med Nat Iasi | 100 名幼年慢性關節炎兒童，比較 diclofenac、paduden 與 aspirin 的效果 |
| [8422565](https://pubmed.ncbi.nlm.nih.gov/8422565/) | 1993 | Review | Br J Rheumatol | 控制關節症狀方面，diclofenac、ibuprofen、tolmetin、naproxen 療效與耐受性相當 |
| [1884567](https://pubmed.ncbi.nlm.nih.gov/1884567/) | 1991 | Review | Clin Pharmacokinet | 幼年關節炎用藥的臨床藥動學回顧 |
| [11735667](https://pubmed.ncbi.nlm.nih.gov/11735667/) | 2001 | Review | Paediatr Drugs | 兒童使用 NSAID 與 paracetamol 的風險與效益比較 |
| [723822](https://pubmed.ncbi.nlm.nih.gov/723822/) | 1978 | 未分類 | Minerva Pediatr | 以 Diclofenac 鈉治療兒童類風濕性關節炎（無摘要） |
| [17474954](https://pubmed.ncbi.nlm.nih.gov/17474954/) | 2007 | 調查 | Paediatr Anaesth | 英國與愛爾蘭兒科麻醉醫師使用 NSAID 的調查；指出 Diclofenac 在 1 歲以上兒童獲准用於幼年類風濕性關節炎 |
| [21175420](https://pubmed.ncbi.nlm.nih.gov/21175420/) | 2010 | Review | Crit Rev Ther Drug Carrier Syst | NSAID 微膠囊化藥物遞送系統（非 Diclofenac 專屬） |

其餘文獻（如 nabumetone、naproxen 回顧、JIA 肺泡出血病例系列、成人 Still 病例報告）與 Diclofenac 關聯較低，未列入。

---

<!-- review:begin hk-lt-20261225-diclofenac-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Diclofenac 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00141102](https://clinicaltrials.gov/study/NCT00141102) | Study Of Celecoxib Or Diclofenac And Omeprazole For Gastrointestinal (GI) Safety In High GI Risk Patients With Arthritis | Phase 4 | Completed | 4484 | Pfizer Investigational Site | 2005-10 – 2009-05 |
| [NCT00650598](https://clinicaltrials.gov/study/NCT00650598) | A Multicentre, Double-Blind, Double-Dummy, Randomised Study of the Analgesic Efficacy and Safety of Valdecoxib Compared to Diclofenac Sodium in Patien… | Phase 4 | Completed | 328 | Pfizer Investigational Site | 2004-03 – 2004-08 |
| [NCT04056845](https://clinicaltrials.gov/study/NCT04056845) | Prospective Randomized Study on the Effects of Valgus Knee Brace for Knee Osteoarthritis in Chinese Patients | N/A | Unknown | 80 | Hospital Authority | 2019-09-01 – 2021-06-30 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 3 項，表中列出 3 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-diclofenac-1 -->

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。資料中未提供劑型與核准適應症文字。以下列出 5 張主要許可證：

<!-- review:begin hk-lic-20261117-diclofenac-1 -->

> **查核更正（2026-11-24）**：原文為「香港共有 20 張有效許可證，皆為單一成分製劑，無已註銷者。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-diclofenac-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-37120 | VOLTAREN SR 75 TAB | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-36029 | VOLTAREN SUPP 50MG (FOR ADULTS) | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-66111 | VOLTAREN SR PROLONGED-RELEASE TABLETS 100MG | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-25362 | DICLOFENAC SOD INJ 25MG/ML | 單一成分 | STAR MEDICAL SUPPLIES LTD | 有效 |
| HK-53619 | VOLTA EMULSION GEL 1% W/W | 單一成分 | GAILY PHARMACEUTICAL COMPANY LIMITED | 有效 |

上表列出其中 5 張（共 204 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-diclofenac-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Diclofenac 在資料中有 204 項註冊，其中 190 項仍在現行名單，14 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | diclofenac sodium | 144 |
| 有效成分組合（註冊名單原文） | diclofenac sodium (as diclofenac diethylamine) | 22 |
| 有效成分組合（註冊名單原文） | diclofenac potassium | 12 |
| 有效成分組合（註冊名單原文） | diclofenac diethylamine | 8 |
| 有效成分組合（註冊名單原文） | diclofenac sodium; lignocaine hydrochloride | 2 |
| 有效成分組合（註冊名單原文） | diclofenac sodium; paracetamol | 2 |
| 註冊證持有商 | WELLDONE PHARMACEUTICALS LIMITED | 21 |
| 註冊證持有商 | EUROPHARM LAB CO LTD | 19 |
| 註冊證持有商 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 10 |
| 註冊證持有商 | YUNG SHIN CO LTD | 9 |
| 註冊證持有商 | JULIUS CHEN & COMPANY (HK) LIMITED | 9 |
| 註冊證持有商 | 其餘 47 項 | 122 |
| 製劑類別 | 單一成分 | 186 |
| 製劑類別 | 複方 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 190 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-diclofenac-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來源為知識圖譜的藥物-疾病禁忌關聯，非仿單內容）：
  - 心血管：高血壓、鬱血性心衰竭、心肌梗塞、腦中風、腦梗塞、冠狀動脈血栓、心血管疾病
  - 消化道：消化性潰瘍（含活動性）、發炎性腸道疾病
  - 肝臟：肝衰竭、肝病、藥物性肝損傷、膽囊疾病
  - 呼吸道：氣喘（含內因性、過敏性）
  - 血液：凝血疾病、貧血、血紅素病變
  - 代謝：糖尿病、糖尿病酮酸中毒
  - 其他：物質濫用／依賴、角膜炎
- **藥物交互作用**：共查得 100 筆，以下為部分代表：
  - 中度：Acetylsalicylic acid（阿斯匹靈）、Hydrocortisone、Dexamethasone、Betamethasone、Triamcinolone、Budesonide 等皮質類固醇；Metformin、Glimepiride、Glipizide、Chlorpropamide 等降血糖藥；Mesalazine、Balsalazide、Aprepitant
  - 輕度：Famotidine、Ranitidine、Cimetidine

仿單的警語與禁忌資料尚未取得，完整安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**（排名第 1 的預測：頭皮單純性毛髮稀少症；JIA 列為研究問題）

**理由：**
- 排名前 8 及第 10 的預測皆無臨床試驗、無文獻，且機轉上與 COX 抑制沒有合理連結，分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病間相似性，而非生物學證據，不建議推進。
- JIA 雖有機轉合理性與少量兒童使用文獻，但證據為 1980–1990 年代的小規模研究，屬 NSAID 既有用途延伸，非真正的新適應症，證據等級僅 L3。

**若要推進需要：**
- 取得 Diclofenac 的作用機轉資料與香港仿單的警語、禁忌
- 若評估 JIA，需確認香港許可證是否涵蓋兒童適應症，並與現行 DMARD／生物製劑治療指引比較 NSAID 的定位
- 兒童劑量與心血管、腸胃、肝臟風險的安全性監測計畫
- 針對任何預測新適應症，需先有前臨床或機轉研究支持，才值得進一步評估

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「香港共有 20 張有效許可證，皆為單一成分製劑，無已註銷者。」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Diclofenac Sodium Delayed Release (diclofenac sodium) prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bc99e6af-7050-4653-a681-5b252305a970) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 190 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 3 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

