---
layout: default
title: Capmatinib
parent: 僅模型預測 (L5)
nav_order: 154
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Capmatinib：預測新適應症為類風濕性關節炎 (Rheumatoid Arthritis)（證據等級 L5）。原適應症：許可證資料未載明"
monitor_inn: "Capmatinib"
predicted_indications: ["rheumatoid arthritis", "brachydactyly-syndactyly syndrome"]
---

# Capmatinib
{: .fs-9 }

證據等級: **L5** | 預測適應症: **2** 個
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

## Capmatinib：從 MET 陽性腫瘤治療到類風濕性關節炎
{: .text-alpha }

## 一句話總結

Capmatinib 是一種選擇性 MET 酪胺酸激酶抑制劑，在香港已取得許可證上市。
TxGNN 模型預測它可能對**類風濕性關節炎 (Rheumatoid Arthritis)** 有效，
但目前**沒有臨床試驗**，只有 **1 篇**一般性文獻（激酶抑制劑綜述），與類風濕性關節炎沒有直接關聯，證據相當薄弱。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 許可證資料未載明 |
| 預測新適應症 | 類風濕性關節炎 (Rheumatoid Arthritis) |
| TxGNN 預測分數 | 0.9945 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

Capmatinib 是選擇性 MET 酪胺酸激酶抑制劑。根據美國 FDA 核准的 Capmatinib 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Capmatinib 是一種以 MET（包括 exon 14 跳躍所產生的突變型）為標靶的激酶抑制劑。MET exon 14 跳躍會產生一種缺少調節區域的蛋白質，使其負向調節作用減弱，進而導致下游 MET 訊息傳遞增加。」英文原文："Capmatinib is a kinase inhibitor that targets MET, including the mutant variant produced by exon 14 skipping. MET exon 14 skipping results in a protein with a missing regulatory domain that reduces its negative regulation leading to increased downstream MET signaling."（[DailyMed: Tabrecta (capmatinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=455892c3-d144-4ba8-9ab4-79cabff9876d)，版本日期 2026-10-26；查閱日期 2026-11-19）。

MET 訊號被認為與類風濕性關節炎的滑膜發炎與血管新生有關，因此在機轉上有一定合理性。不過，目前唯一連結的文獻是 2021 年一篇涵蓋 FDA 核准激酶抑制劑的綜述，並未提供任何類風濕性關節炎的專屬數據。

因此，高預測分數只是計算模型的結果，沒有臨床證據支持。此外，TxGNN 在此藥物的其他高分預測（如罕見先天發育症候群）也多缺乏機轉依據，應謹慎看待模型分數。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [33513356](https://pubmed.ncbi.nlm.nih.gov/33513356/) | 2021 | Review | Pharmacological Research | FDA 核准小分子蛋白激酶抑制劑的性質整理，無類風濕性關節炎專屬數據 |

<!-- review:begin hk-lt-20261225-capmatinib-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Capmatinib 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT02795429](https://clinicaltrials.gov/study/NCT02795429) | Phase Ib/II Study of INC280 + PDR001 or PDR001 Single Agent in Advanced HCC | Phase 1/2 | Completed | 89 | Novartis Investigative Site | 2016-06-15 – 2021-06-24 |
| [NCT04139317](https://clinicaltrials.gov/study/NCT04139317) | Safety and Efficacy of Capmatinib (INC280) Plus Pembrolizumab vs Pembrolizumab Alone in NSCLC With PD-L1≥ 50% | Phase 2 | Terminated | 76 | Novartis Investigative Site | 2020-01-22 – 2023-02-07 |
| [NCT01737827](https://clinicaltrials.gov/study/NCT01737827) | Study Efficacy and Safety of INC280 in Patients With Advanced Hepatocellular Carcinoma. | Phase 2 | Terminated | 38 | Novartis Investigative Site | 2013-03-25 – 2023-05-24 |
| [NCT03742349](https://clinicaltrials.gov/study/NCT03742349) | Study of Safety and Efficacy of Novel Immunotherapy Combinations in Patients With Triple Negative Breast Cancer (TNBC). | Phase 1 | Terminated | 64 | Novartis Investigative Site | 2019-01-31 – 2023-02-06 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 4 項，表中列出 4 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-capmatinib-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66993 | TABRECTA TABLETS 200MG | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-66992 | TABRECTA TABLETS 150MG | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證均為單一成分製劑，持證商為 Novartis Pharmaceuticals (HK) Limited。

<!-- review:begin hk-lic-20261201s-capmatinib-1 -->

> **查核更正（2026-12-01）**：原文為「兩張許可證均為單一成分、現行有效，持證商為 Novartis Pharmaceuticals (HK) Limited。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-capmatinib-1 -->

<!-- review:begin hk-lf-20261225-capmatinib-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Capmatinib 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | capmatinib (as hydrochloride) | 2 |
| 註冊證持有商 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 2 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-capmatinib-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（MET 酪胺酸激酶抑制劑） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單的警語與注意事項 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

## 安全性考量

- **藥物交互作用**：本報告彙整的資料共記錄 100 筆交互作用，以下列出部分重點：
  - **嚴重（Major）**：Dexamethasone、Clarithromycin
  - **中度（Moderate）**：Metformin、Alosetron、Loperamide、Aprepitant、Empagliflozin、Naltrexone 等
  - **輕微（Minor）**：Rabeprazole、Omeprazole、Esomeprazole、Lansoprazole、Pantoprazole 等質子幫浦抑制劑
- **其他安全訊號**：一篇文獻報告 crizotinib（另一種 MET/ALK 抑制劑）與 sofosbuvir/velpatasvir 的藥物交互作用造成心臟毒性，提示同類藥物併用時需留意，但該報告並非針對 capmatinib。

香港仿單的警語與禁忌症資料尚未取得，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自 TxGNN 模型（證據等級 L5），沒有任何臨床試驗，唯一的文獻是與類風濕性關節炎無直接關聯的一般性綜述。
- 腫瘤用的標靶藥物若要用於慢性發炎性疾病，需審慎評估長期安全性，且現有的 Major 等級交互作用（如 dexamethasone、clarithromycin）在類風濕性關節炎患者中可能相當常見。

**若要推進需要：**
- 取得 MET 訊號在類風濕性關節炎的專屬證據（細胞或動物模型）
- 取得詳細的作用機轉資料（MOA）
- 取得香港原廠仿單的警語與禁忌症，完成安全性初篩
- 評估與現有類風濕性關節炎治療（如類固醇、免疫抑制劑）的併用風險
- 若考慮其他預測方向，以「心臟疾病」為例，目前僅有 1 篇前臨床研究（顯示 capmatinib 可減輕 doxorubicin 心臟毒性與 cisplatin 腎毒性），證據等級為 L4，同樣屬 Hold，需人體資料才能進一步評估

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Tabrecta (capmatinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=455892c3-d144-4ba8-9ab4-79cabff9876d) |
| 2026-12-01 | 「兩張均單一成分、現行有效」→「上表所列均為單一成分」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 4 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

