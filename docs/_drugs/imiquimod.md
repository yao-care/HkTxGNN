---
layout: default
title: Imiquimod
parent: 僅模型預測 (L5)
nav_order: 465
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Imiquimod"
predicted_indications: ["pre-malignant neoplasm", "benign neoplasm of buccal mucosa", "cervical neuroblastoma", "odontogenic cyst", "benign neoplasm of tongue", "nasopharyngeal teratoma", "cystic neoplasm", "inner ear neoplasm", "neoplasm of major salivary gland", "schwannoma of jugular foramen"]
description: "Imiquimod：預測新適應症為癌前病變 (pre-malignant neoplasm)（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Imiquimod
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

## Imiquimod: 癌前病變 (pre-malignant neoplasm)
{: .text-alpha }

## 一句話總結

Imiquimod 是外用免疫調節劑，原本用於尋常疣、肛門生殖器 HPV 感染、光化性角化症及淺表多發性基底細胞癌等皮膚疾病。
TxGNN 模型預測它可能對**癌前病變 (Pre-malignant Neoplasm)** 有效，
目前有 **2 個臨床試驗**和 **9 篇文獻**支持這個方向。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 癌前病變 (pre-malignant neoplasm) |
| TxGNN 預測分數 | 0.9992 |
| 證據等級 | L5（依本報告規則嚴格判定；詳見下方說明） |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Proceed with Guardrails |

**證據等級說明：** 2 個臨床試驗中，1 個為已完成的 Phase 3 開放性單組試驗（n=20，光化性角化症），另 1 個為提前終止的 Phase 3 RCT（僅納入 9 人，無可用結論）。依判定規則，這不符合 L1/L2 所需的已完成 RCT。文獻中有 2 篇 Cochrane 系統性回顧（屬 L3 層級），但並非針對 imiquimod 的對照試驗結論。因此保守評為 **L3**（有系統性回顧與少量臨床研究，但缺乏已完成的對照試驗）。
> 註：上表「L5」應更正為 **L3**。

---

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Imiquimod 作用機轉（非官方翻譯）：「類鐸受體 7 促效劑」。英文原文："Toll-like receptor 7 agonist"（[ChEMBL CHEMBL1282 (imiquimod): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1282)，CC BY-SA 3.0；查閱日期 2026-12-01）。根據已知資訊，imiquimod 是 TLR7（Toll-like receptor 7）促效劑，能誘導局部第一型干擾素與促發炎細胞激素釋放，活化先天與適應性免疫反應。

原適應症中的光化性角化症本身就是典型的癌前皮膚病變，而肛門生殖器 HPV 感染則與外陰、肛門、子宮頸的上皮內贅瘤有共同病因。免疫活化清除異常上皮的機轉，在邏輯上可延伸到 VIN、AIN、CIN 等癌前病變，因此模型的預測在生物學上相當連貫。

---

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00175643](https://clinicaltrials.gov/study/NCT00175643) | Phase 3 | 完成 | 20 | 開放性單組試驗，評估 5% imiquimod 每週 3 天、1–2 個療程治療頭部光化性角化症的效果持續時間；樣本小、無對照 |
| [NCT02329171](https://clinicaltrials.gov/study/NCT02329171) | Phase 3 | 提前終止 | 9 | 隨機對照試驗，外用 imiquimod 治療高度子宮頸上皮內贅瘤（CIN 2-3），僅納入 9 人，無法得出療效結論 |

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [23235673](https://pubmed.ncbi.nlm.nih.gov/23235673/) | 2012 | Cochrane 系統性回顧 | Cochrane Database Syst Rev | 肛管上皮內贅瘤（AIN）的介入治療回顧 |
| [21491403](https://pubmed.ncbi.nlm.nih.gov/21491403/) | 2011 | Cochrane 系統性回顧 | Cochrane Database Syst Rev | 高度外陰上皮內贅瘤（VIN）的藥物介入回顧 |
| [26516853](https://pubmed.ncbi.nlm.nih.gov/26516853/) | 2015 | Review | Int J Mol Sci | 非黑色素瘤皮膚癌的光動力療法合併治療 |
| [15584683](https://pubmed.ncbi.nlm.nih.gov/15584683/) | 2004 | Review | Semin Cutan Med Surg | 非黑色素瘤皮膚癌與前驅病變的外用治療，含 imiquimod |
| [20505896](https://pubmed.ncbi.nlm.nih.gov/20505896/) | 2010 | Review | Skin Therapy Lett | 光化性角化症的現行處置 |
| [30284955](https://pubmed.ncbi.nlm.nih.gov/30284955/) | 2019 | Case report | Int J STD AIDS | 腎臟移植受者的高度 VIN 以 imiquimod 5% 成功治療 |
| [15601490](https://pubmed.ncbi.nlm.nih.gov/15601490/) | 2004 | Case report | Int J STD AIDS | 陰莖鮑恩樣丘疹病以 imiquimod 5% 成功清除 |
| [29500135](https://pubmed.ncbi.nlm.nih.gov/29500135/) | 2018 | 前臨床（動物） | Urol Oncol | TLR7 促效劑膀胱內給藥的大鼠藥動/藥效研究 |

---

<!-- review:begin hk-lt-20261225-imiquimod-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Imiquimod 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT04143451](https://clinicaltrials.gov/study/NCT04143451) | Intradermal Influenza Vaccine With Topical Imiquimod in Elderly and Chronic Illness Patients | Phase 3 | Unknown | 4000 | University of Hong Kong, Queen Mary Hospital | 2019-10-23 – 2023-03-31 |
| [NCT03307902](https://clinicaltrials.gov/study/NCT03307902) | ID HBV Vaccination With Imiquimod in OBI | Phase 2/3 | Completed | 120 | University of Hong Kong | 2016-10-01 – 2019-07-31 |
| [NCT02621112](https://clinicaltrials.gov/study/NCT02621112) | HBV Vaccine in Renal Failure Patients | Phase 2/3 | Completed | 94 | University of Hong Kong, Queen Mary Hospital | 2016-01 – 2019-03 |
| [NCT01508884](https://clinicaltrials.gov/study/NCT01508884) | Intradermal Trivalent Influenza Vaccine With Imiquimod | N/A | Completed | 93 | The University of Hong Kong, Queen Mary Hospital | 2012-01 – 2012-12 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 4 項，表中列出 4 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-imiquimod-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-44090 | ALDARA CREAM 5% | 單一成分 | INOVA PHARMACEUTICALS (HONG KONG) LIMITED | 有效 |
| HK-68923 | IMIQUIMOD CREAM USP 5% W/W | 單一成分 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-imiquimod-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Imiquimod 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | imiquimod | 2 |
| 註冊證持有商 | INOVA PHARMACEUTICALS (HONG KONG) LIMITED | 1 |
| 註冊證持有商 | HONG KONG MEDICAL SUPPLIES LTD | 1 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-imiquimod-1 -->

## 安全性考量

- **知識圖譜標示的禁忌相關疾病**（非仿單文字）：光誘發反應、光敏感疾病、自體免疫疾病、移植物抗宿主病、曬傷。
- **藥物交互作用**：共查得 59 筆，目前皆未分級，例如 pantoprazole、morphine、omeprazole、prednisone、simvastatin、warfarin、clopidogrel 等；臨床意義需另行查證。
- **口腔黏膜使用的警示**：有個案報告指出，口腔乳突瘤病在使用 imiquimod 期間發生惡性轉化（PMID 12719972），off-label 口腔使用需特別謹慎。

其他警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 機轉（TLR7 免疫活化）與已確立的光化性角化症適應症高度相關，且已有 VIN、AIN 等病例報告與系統性回顧支持；香港的註冊情況見本頁快速總覽與許可證表。
- 但直接證據薄弱：唯一完成的 Phase 3 為小型單組試驗，CIN 的 RCT 提前終止，尚無足夠對照數據確認療效。

<!-- review:begin hk-lic-20261201s-imiquimod-1 -->

> **查核更正（2026-12-01）**：原文為「機轉（TLR7 免疫活化）與已確立的光化性角化症適應症高度相關，且已有 VIN、AIN 等病例報告與系統性回顧支持；香港已有 2 張有效許可證。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-imiquimod-1 -->

**若要推進需要：**
- 取得香港仿單的警語、禁忌與核准適應症文字。
- 補充 imiquimod 作用機轉的正式資料。
- 針對特定癌前病變（如 VIN、AIN、CIN）設計足夠樣本的對照試驗。
- 建立局部皮膚反應與全身性免疫反應的監測計畫，並排除自體免疫疾病、光敏感等高風險族群。
- 口腔、黏膜等 off-label 部位使用應限於研究情境。

---

**其他預測適應症的簡要說明：** 口腔黏膜良性腫瘤與齒源性囊腫僅有前臨床或間接證據（建議列為研究問題）；其餘預測（頸部神經母細胞瘤、鼻咽畸胎瘤、內耳腫瘤、唾液腺腫瘤、頸靜脈孔神經鞘瘤等）缺乏實質證據，建議暫緩（Hold）。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-12-01 修訂，前版保留於紀錄） | [ChEMBL CHEMBL1282 (imiquimod): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1282) |
| 2026-12-01 | 「香港已有 2 張有效許可證」→ 註冊情況指向快速總覽與許可證表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 4 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

