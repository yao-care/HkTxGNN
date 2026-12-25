---
layout: default
title: Ponatinib
parent: 僅模型預測 (L5)
nav_order: 714
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Ponatinib：預測新適應症為牙齦纖維瘤病 (Fibromatosis, gingival)（證據等級 L5）。原適應症：慢性骨髓性白血病（BCR-ABL1 陽性）"
monitor_inn: "PONATINIB"
predicted_indications: ["fibromatosis, gingival", "liposarcoma"]
---

# Ponatinib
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

## Ponatinib：從慢性骨髓性白血病到牙齦纖維瘤病
{: .text-alpha }

## 一句話總結

Ponatinib 是一種多標靶酪胺酸激酶抑制劑，原本用於 BCR-ABL1 陽性的慢性骨髓性白血病。
TxGNN 模型預測它可能對**牙齦纖維瘤病 (Fibromatosis, gingival)** 有效，但目前**沒有臨床試驗，也沒有文獻**支持，僅有模型預測分數。
另一個預測方向**脂肪肉瘤 (Liposarcoma)** 有 **1 篇**前臨床文獻，可作為後續研究參考。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 慢性骨髓性白血病（BCR-ABL1 陽性） |
| 預測新適應症 | 牙齦纖維瘤病 (Fibromatosis, gingival) |
| TxGNN 預測分數 | 0.9904 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

註：香港許可證資料中未載明核准適應症，原適應症取自藥品資料，並非來自 TxGNN 模型（深度學習）的預測。

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ponatinib 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Ponatinib 是一種激酶抑制劑。於體外試驗中，ponatinib 可抑制 ABL 及 T315I 突變型 ABL 的酪胺酸激酶活性，其 IC 50 濃度分別為 0.4 nM 及 2.0 nM。Ponatinib 於體外亦可抑制其他激酶的活性，IC 50 濃度介於 0.1 nM 至 20 nM 之間，包括 VEGFR、PDGFR、FGFR、EPH 受體及 SRC 激酶家族的成員，以及 KIT、RET、TIE2 及 FLT3。」英文原文："Ponatinib is a kinase inhibitor. Ponatinib inhibited the in vitro tyrosine kinase activity of ABL and T315I mutant ABL with IC 50 concentrations of 0.4 nM and 2.0 nM, respectively. Ponatinib inhibited the in vitro activity of additional kinases with IC 50 concentrations between 0.1 nM and 20 nM, including members of the VEGFR, PDGFR, FGFR, EPH receptors and SRC families of kinases, and KIT, RET, TIE2, and FLT3."（[DailyMed: Iclusig (ponatinib hydrochloride) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=16d804b6-4957-43ee-b18c-3b36ec37c5ac)，版本日期 2026-08-14；查閱日期 2026-11-19）。根據已知資訊，Ponatinib 是多標靶酪胺酸激酶抑制劑，作用標靶包括 BCR-ABL、FGFR、PDGFR、VEGFR、SRC 與 KIT。它在 BCR-ABL1 陽性慢性骨髓性白血病中的療效已被證實。

就牙齦纖維瘤病而言，PDGFR 等激酶訊號參與纖維母細胞增生與纖維化，理論上可能與組織纖維性過度生長有關。但這只是推測，沒有任何針對此疾病的證據支持。

此外，遺傳性牙齦纖維瘤病是罕見且多為良性的疾病。Ponatinib 已知的心血管風險（動脈阻塞事件、高血壓、心衰竭）與肝毒性，與這類良性疾病的治療利益相比，風險明顯偏高。

**次要預測：脂肪肉瘤 (Liposarcoma)**（TxGNN 分數 0.9900，證據等級 L4，建議 Research Question）
有 1 篇 2017 年的前臨床研究（激酶譜分析、RNAi 與藥物篩選），指出脂肪肉瘤中可能存在可成藥的激酶標靶。這提供間接、可產生假說的線索，顯示 ponatinib 所作用的激酶途徑（如 FGFR、PDGFR、SRC）可能與脂肪肉瘤相關。但現有資料未提供摘要內容，無法確認該研究是否實際測試過 ponatinib 或其活性。

---

## 臨床試驗證據

目前無相關臨床試驗登記。（牙齦纖維瘤病與脂肪肉瘤皆然。）

---

## 文獻證據

牙齦纖維瘤病：目前無相關文獻。

脂肪肉瘤（次要預測）：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [29132397](https://pubmed.ncbi.nlm.nih.gov/29132397/) | 2017 | 前臨床研究 | Journal of Hematology & Oncology | 以激酶譜分析、RNAi 與藥物篩選找出脂肪肉瘤中可成藥的激酶標靶 |

---

<!-- review:begin hk-lt-20261225-ponatinib-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Ponatinib 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01650805](https://clinicaltrials.gov/study/NCT01650805) | Ponatinib in Newly Diagnosed Chronic Myeloid Leukemia (CML) (EPIC) | Phase 3 | Terminated | 307 | Prince of Wales Hospital, Site #974 · Queen Mary Hospital, Site #973 | 2012-06 – 2013-10 |
| [NCT02467270](https://clinicaltrials.gov/study/NCT02467270) | Ponatinib in Participants With Resistant Chronic Phase Chronic Myeloid Leukemia (CP-CML) to Characterize the Efficacy and Safety of a Range of Doses | Phase 2 | Completed | 283 | Queen Mary Hospital | 2015-07-13 – 2025-04-23 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-ponatinib-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66052 | ICLUSIG TABLETS 15MG | 單一成分 | OTSUKA PHARMACEUTICAL (H.K.) LIMITED | 有效 |
| HK-66051 | ICLUSIG TABLETS 45MG | 單一成分 | OTSUKA PHARMACEUTICAL (H.K.) LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證皆為單方製劑，持有者為 Otsuka Pharmaceutical (H.K.) Limited。

<!-- review:begin hk-lic-20261201s-ponatinib-1 -->

> **查核更正（2026-12-01）**：原文為「兩張許可證皆為有效的單方製劑，持有者為 Otsuka Pharmaceutical (H.K.) Limited。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-ponatinib-1 -->

---

<!-- review:begin hk-lf-20261225-ponatinib-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Ponatinib 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | ponatinib (as hydrochloride) | 2 |
| 註冊證持有商 | OTSUKA PHARMACEUTICAL (H.K.) LIMITED | 2 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-ponatinib-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（多標靶酪胺酸激酶抑制劑） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單；依已知風險，建議關注血液學參數、肝功能與心血管狀態 |
| 處置防護 | 請參考原廠仿單 |

---

## 安全性考量

- **藥物交互作用**：已查詢到 100 筆交互作用，以下列出部分：
  - **重大 (Major)**：Acetylsalicylic acid（阿斯匹靈）、Clarithromycin（克拉黴素）
  - **中度 (Moderate)**：Loperamide、Aprepitant、Dexamethasone、Naldemedine、Naltrexone、Metronidazole、Miconazole
  - **輕微 (Minor)**：Famotidine、Ranitidine、Omeprazole、Pantoprazole 等制酸劑與質子幫浦抑制劑
- **已知風險（來自預測推論資料）**：動脈阻塞事件、高血壓、心衰竭、肝毒性。

其他警語與禁忌症資料不足，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**（牙齦纖維瘤病）

**理由：**
- 僅有模型預測分數，沒有臨床試驗或文獻，證據等級為 L5。且該疾病多為良性，ponatinib 的心血管與肝毒性風險難以接受。
- 脂肪肉瘤方向有初步前臨床線索（L4），較適合列為研究問題，而非臨床推進。

**若要推進需要：**
- 取得 ponatinib 的作用機轉資料（MOA），釐清與目標疾病的機轉關聯
- 取得香港仿單的警語與禁忌症
- 查閱 PMID 29132397 全文，確認是否有 ponatinib 的專屬結果
- 確認脂肪肉瘤各亞型（如 MDM2/CDK4 擴增型）的標靶表現，並進行前臨床模型驗證
- 在任何臨床考量之前，先制定心血管風險評估與監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Iclusig (ponatinib hydrochloride) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=16d804b6-4957-43ee-b18c-3b36ec37c5ac) |
| 2026-12-01 | 「兩張皆有效單方」→「上表所列皆為單方」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

