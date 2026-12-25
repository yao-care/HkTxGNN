---
layout: default
title: Imatinib
parent: 僅模型預測 (L5)
nav_order: 459
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Imatinib"
predicted_indications: ["heart fibrosarcoma", "fibroblastic neoplasm", "conventional fibrosarcoma", "kidney fibrosarcoma", "low grade fibromyxoid sarcoma", "liposarcoma", "liver fibrosarcoma", "autosomal recessive familial Mediterranean fever", "ovarian myxoid liposarcoma", "familial rhabdoid tumor"]
description: "Imatinib：預測新適應症為心臟纖維肉瘤 (heart fibrosarcoma)（證據等級 L5）。香港藥劑製品註冊：18 張（有效 18 張）"
---

# Imatinib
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

## Imatinib: 心臟纖維肉瘤 (heart fibrosarcoma)
{: .text-alpha }

## 一句話總結

Imatinib 是酪胺酸激酶抑制劑，原本用於慢性骨髓性白血病（CML）、胃腸道間質瘤（GIST）、隆突性皮膚纖維肉瘤、肥大細胞增生症及嗜酸性白血球增多症等疾病。
TxGNN 模型預測它可能對**心臟纖維肉瘤 (Heart Fibrosarcoma)** 有效，但目前**無臨床試驗**，僅有 **1 篇**一般性文獻，且與心臟腫瘤無直接關聯，證據相當薄弱。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 心臟纖維肉瘤 (heart fibrosarcoma) |
| TxGNN 預測分數 | 0.9994 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 18 張／共 18 張） |
| 許可證數 | 18 張（有效 18 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Imatinib 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Imatinib mesylate是一種蛋白質酪胺酸激酶抑制劑，可抑制BCR-ABL酪胺酸激酶，此為CML中費城染色體異常所產生的持續活化異常酪胺酸激酶。Imatinib可抑制BCR-ABL陽性細胞株以及費城染色體陽性慢性骨髓性白血病之新鮮白血病細胞的增生，並誘導其凋亡。」英文原文："Imatinib mesylate is a protein-tyrosine kinase inhibitor that inhibits the BCR-ABL tyrosine kinase, the constitutive abnormal tyrosine kinase created by the Philadelphia chromosome abnormality in CML. Imatinib inhibits proliferation and induces apoptosis in BCR-ABL positive cell lines as well as fresh leukemic cells from Philadelphia chromosome positive chronic myeloid leukemia."（[DailyMed: Gleevec (imatinib mesylate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=211ef2da-2868-4a77-8055-1cb2cd78e24b)，版本日期 2026-07-13；查閱日期 2026-11-19）。根據文獻與已知資訊，Imatinib 抑制 PDGFR 與 KIT。隆突性皮膚纖維肉瘤（DFSP）帶有 COL1A1-PDGFB 融合，會持續活化 PDGFRB 訊號，這是 Imatinib 在該病的作用基礎。

纖維母細胞來源的肉瘤在組織學上相近，因此模型把 Imatinib 與心臟纖維肉瘤連結起來，機轉上是合理但**間接**的推論。

不過，目前沒有任何心臟腫瘤的專屬資料。唯一一篇文獻是藥物簡訊，討論 Imatinib 的新適應症，並非針對心臟腫瘤。因此這個高分預測目前缺乏臨床支持。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [18623899](https://pubmed.ncbi.nlm.nih.gov/18623899/) | 2008 | Review | Prescrire International | 評論 Imatinib 的新增適應症，指出證據並不穩固；Ph+ 急性淋巴性白血病的試驗顯示血液學反應率高於化療，但與心臟腫瘤無關 |

---

<!-- review:begin hk-lt-20261225-imatinib-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Imatinib 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01742299](https://clinicaltrials.gov/study/NCT01742299) | Study to Allow Access to Imatinib for Patients Who Are on Imatinib Treatment in a Novartis-sponsored Study and Are Benefiting From the Treatment as Ju… | Phase 4 | Completed | 155 | Novartis Investigative Site | 2013-03-26 – 2026-04-20 |
| [NCT00471497](https://clinicaltrials.gov/study/NCT00471497) | A Study of Imatinib Versus Nilotinib in Adult Patients With Newly Diagnosed Philadelphia Chromosome Positive (Ph+) Chronic Myelogenous Leukemia in Chr… | Phase 3 | Completed | 846 | Novartis Investigative Site | 2007-07-31 – 2019-08-21 |
| [NCT00785785](https://clinicaltrials.gov/study/NCT00785785) | A Study of Nilotinib Versus Imatinib in GIST Patients | Phase 3 | Completed | 644 | Novartis Investigative Site | 2009-03 – 2014-10 |
| [NCT00574873](https://clinicaltrials.gov/study/NCT00574873) | Compare Bosutinib To Imatinib In Subjects With Newly Diagnosed Chronic Phase Philadelphia Chromosome Positive CML | Phase 3 | Completed | 502 | Prince Of Wales Hospital | 2008-02-05 – 2015-05-27 |
| [NCT03007147](https://clinicaltrials.gov/study/NCT03007147) | Imatinib Mesylate and Combination Chemotherapy in Treating Patients With Newly Diagnosed Philadelphia Chromosome Positive Acute Lymphoblastic Leukemia | Phase 3 | Active Not Recruiting | 352 | Hong Kong Children's Hospital | 2017-08-08 – 2034-09-30 |
| [NCT01650805](https://clinicaltrials.gov/study/NCT01650805) | Ponatinib in Newly Diagnosed Chronic Myeloid Leukemia (CML) (EPIC) | Phase 3 | Terminated | 307 | Prince of Wales Hospital, Site #974 · Queen Mary Hospital, Site #973 | 2012-06 – 2013-10 |
| [NCT00372567](https://clinicaltrials.gov/study/NCT00372567) | Safety And Effectiveness Of Daily Dosing With Sunitinib Or Imatinib In Patients With Gastrointestinal Stromal Tumors | Phase 3 | Terminated | 69 | Pfizer Investigational Site | 2007-06 – 2009-11 |
| [NCT07493408](https://clinicaltrials.gov/study/NCT07493408) | Asciminib & Standard-of-Care Integration in Maintenance Therapy for POST Allogeneic Stem Cell Transplant (Allo-HSCT) of Patient With Ph+ B-ALL or Blas… | Phase 2 | Not Yet Recruiting | 45 | The University of Hong Kong | 2026-03-30 – 2037-12-31 |
| [NCT03241199](https://clinicaltrials.gov/study/NCT03241199) | The Efficacy and Safety of Induction-Maintenance Protocol for Patients With Chronic Myelogenous Leukaemia | Phase 2 | Unknown | 15 | The University of Hong Kong | 2017-08-01 – 2021-01-01 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 9 項，表中列出 9 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-imatinib-1 -->

## 香港上市資訊

香港含本藥成分的許可證皆為單一成分（無複方；張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表），以下列出部分主要許可證。資料中未提供劑型與核准適應症文字。

<!-- review:begin hk-lic-20261201s-imatinib-1 -->

> **查核更正（2026-12-01）**：原文為「香港共有 18 張有效單一成分許可證（無複方、無已註銷），以下列出 5 張主要許可證。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-imatinib-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68317 | GLIVEC TABLETS 100MG | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-62351 | IMAKREBIN FILM-COATED TABLETS 400MG | 單一成分 | LOTUS PHARMACEUTICAL HK LIMITED | 有效 |
| HK-65126 | IMATINIB-AFT CAPSULES 400MG | 單一成分 | DKSH HONG KONG LIMITED | 有效 |
| HK-67141 | IMATINIB MYLAN TABLETS 100MG | 單一成分 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |
| HK-63407 | ACCORD IMATINIB TABLET 400MG | 單一成分 | I & C (HONG KONG) LIMITED | 有效 |

上表列出其中 5 張（共 18 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-imatinib-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Imatinib 在資料中有 18 項註冊，其中 18 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | imatinib (as mesilate) | 18 |
| 註冊證持有商 | LOTUS PHARMACEUTICAL HK LIMITED | 2 |
| 註冊證持有商 | DKSH HONG KONG LIMITED | 2 |
| 註冊證持有商 | TRENTON-BOMA LTD | 2 |
| 註冊證持有商 | I & C (HONG KONG) LIMITED | 2 |
| 註冊證持有商 | SINO PACIFIC PHARMA COMPANY LIMITED | 2 |
| 註冊證持有商 | 其餘 6 項 | 8 |
| 製劑類別 | 單一成分 | 18 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 18 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-imatinib-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（酪胺酸激酶抑制劑） |
| 骨髓抑制風險 | 請參考原廠仿單；知識圖譜顯示與嗜中性白血球低下、血小板低下、貧血相關的禁忌關聯 |
| 監測項目 | 建議監測 CBC、肝功能、腎功能 |

其餘項目（致吐性分級、處置防護）請參考原廠仿單的警語與注意事項。

---

## 安全性考量

- **知識圖譜禁忌關聯（非仿單內容）**：包含肝衰竭、肝病、腎病、充血性心衰竭、心臟瓣膜疾病、心包積液、血小板低下、嗜中性白血球低下、顆粒球缺乏症、貧血、肺水腫、腦水腫、糖尿病、活動性消化性潰瘍、低磷血症等。對心臟腫瘤病人尤其需留意心臟相關的關聯。
- **藥物交互作用**：共查得 100 筆，以下為部分主要項目：
  - **嚴重 (Major)**：Eliglustat、Naloxegol
  - **中度 (Moderate)**：Hydrocortisone、Dexamethasone、Clarithromycin、Cimetidine、Pioglitazone、Morphine、Aprepitant、Glimepiride 等

原廠仿單的警語與禁忌資料尚未取得，完整安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 心臟纖維肉瘤沒有任何臨床試驗，唯一的文獻也與該疾病無關，預測僅來自模型與間接機轉推論。
- 仿單安全性資料與詳細作用機轉資料皆有缺口，無法進入安全性篩選。

**若要推進需要：**
- 取得香港衛生署仿單，補齊警語與禁忌。
- 取得完整的作用機轉資料。
- 搜尋 Imatinib 用於心臟肉瘤的病例報告或病例系列，並確認腫瘤是否有 PDGFR/KIT 活化。
- 評估心臟毒性風險，因為此為心臟原發腫瘤病人，且 TxGNN 模型（深度學習）的預測可能反映模型學到的相關疾病之間的相似性，並非生物學證據。

**補充觀察（其他預測適應症）：**
- 纖維母細胞腫瘤（fibroblastic neoplasm）的文獻幾乎都在討論 DFSP，而 DFSP 已是 Imatinib 的既有適應症，因此並非新的再利用機會。
- 液化脂肪肉瘤（liposarcoma）有 3 個已完成的 Phase 1/2 與 Phase 2 軟組織肉瘤試驗，但機轉上不甚契合，也沒有脂肪肉瘤專屬的結果。
- 家族性地中海熱、卵巢黏液樣脂肪肉瘤、家族性橫紋肌樣瘤等預測則完全沒有證據支持。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Gleevec (imatinib mesylate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=211ef2da-2868-4a77-8055-1cb2cd78e24b) |
| 2026-12-01 | 「18 張有效單一成分（無複方、無已註銷）」→「皆為單一成分（無複方）」＋指向表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 18 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 9 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

