---
layout: default
title: Ruxolitinib
parent: 僅模型預測 (L5)
nav_order: 793
evidence_level: L5
indication_count: 10
monitor_inn: "RUXOLITINIB"
predicted_indications: ["uterine corpus perivascular epithelioid cell tumor", "benign PEComa", "lymphangiomyoma", "lymphangioleiomyomatosis", "liposarcoma", "familial rhabdoid tumor", "lung PEComa", "ovarian myxoid liposarcoma", "hemophagocytic syndrome associated with an infection", "acquired hemophagocytic lymphohistiocytosis associated with malignant disease"]
last_modified_at: 2026-11-24
description: "Ruxolitinib：預測新適應症為子宮體血管周上皮樣細胞腫瘤（證據等級 L5）。原適應症：香港許可證資料未載明核准適應症"
---

# Ruxolitinib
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

## Ruxolitinib：從骨髓增生性疾病到子宮體血管周上皮樣細胞腫瘤
{: .text-alpha }

## 一句話總結

Ruxolitinib 在知識圖譜中與骨髓纖維化、真性紅血球增多症等骨髓增生性疾病有關聯記錄，香港已有 5 張單一成分許可證。
TxGNN 模型預測它可能對**子宮體血管周上皮樣細胞腫瘤**有效，預測分數很高，但目前**沒有任何臨床試驗或文獻**直接支持，屬於純模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證資料未載明核准適應症；知識圖譜記錄的關聯包括骨髓纖維化、真性紅血球增多症、骨髓增生性腫瘤、漿細胞瘤（這是圖譜關聯記錄，不等同核准適應症） |
| 預測新適應症 | 子宮體血管周上皮樣細胞腫瘤 |
| TxGNN 預測分數 | 0.9973 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 5 張／共 5 張） |
| 許可證數 | 5 張（有效 5 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ruxolitinib 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Ruxolitinib 為一種激酶抑制劑，可抑制 Janus 相關激酶（JAKs）JAK1 及 JAK2；此等激酶介導多種對造血及免疫功能具重要性之細胞激素及生長因子的訊息傳遞。JAK 訊息傳遞涉及將 STATs（訊息傳導及轉錄活化因子）募集至細胞激素受體、使其活化，以及隨後 STATs 定位至細胞核，進而調節基因表現。」英文原文："Ruxolitinib, a kinase inhibitor, inhibits Janus Associated Kinases (JAKs), JAK1 and JAK2, which mediate the signaling of a number of cytokines and growth factors that are important for hematopoiesis and immune function. JAK signaling involves recruitment of STATs (signal transducers and activators of transcription) to cytokine receptors, activation, and subsequent localization of STATs to the nucleus leading to modulation of gene expression."（[DailyMed: Jakafi (ruxolitinib) prescribing information, Incyte Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f1c82580-87ae-11e0-bc84-0002a5d5c51b)，版本日期 2026-07-20；查閱日期 2026-11-19）。根據已知資訊，Ruxolitinib 是 JAK1/2 抑制劑，與骨髓增生性疾病在知識圖譜中有關聯記錄。

針對這個預測疾病，可能的連結是血管周上皮樣細胞腫瘤常見 TSC1/TSC2 缺失所致的 mTOR 路徑失調，並可能與 JAK-STAT 訊號有交互作用。這只是推測，所提供的資料中沒有任何研究支持，也無法確認 JAK 抑制能帶來療效。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin hk-lt-20261225-ruxolitinib-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Ruxolitinib 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT04603495](https://clinicaltrials.gov/study/NCT04603495) | Phase 3 Study of Pelabresib (CPI-0610) in Myelofibrosis (MF) (MANIFEST-2) | Phase 3 | Active Not Recruiting | 430 | Princess Margaret Hospital · Prince of Wales Hospital | 2021-04-09 – 2027-06-30 |
| [NCT06079879](https://clinicaltrials.gov/study/NCT06079879) | A Study of Bomedemstat (IMG-7289/MK-3543) Compared to Best Available Therapy (BAT) in Participants With Essential Thrombocythemia and an Inadequate Re… | Phase 3 | Active Not Recruiting | 340 | Queen Mary Hospital ( Site 1901) | 2023-12-31 – 2028-08-18 |
| [NCT02913261](https://clinicaltrials.gov/study/NCT02913261) | Safety and Efficacy of Ruxolitinib Versus Best Available Therapy in Patients With Corticosteroid-refractory Acute Graft vs. Host Disease After Allogen… | Phase 3 | Completed | 310 | Novartis Investigative Site | 2017-03-10 – 2021-04-23 |
| [NCT02598297](https://clinicaltrials.gov/study/NCT02598297) | Phase III Study Investigating the Efficacy and Safety of Ruxolitinib in Early Myelofibrosis Patients With High Molecular Risk Mutations. | Phase 3 | Terminated | 49 | Novartis Investigative Site | 2016-02-03 – 2017-10-23 |
| [NCT06719024](https://clinicaltrials.gov/study/NCT06719024) | Topical Ruxolitinib for Face and Neck Vitiligo of Adult Chinese Patients Refractory to Topical Calcineurin Inhibitor | Phase 2/3 | Active Not Recruiting | 19 | Queen Mary Hospital, Hospital Authority | 2024-11-29 – 2026-12-31 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 5 項，表中列出 5 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-ruxolitinib-1 -->

## 香港上市資訊

下列許可證的核准適應症與劑型欄位在本報告所彙整的資料中皆未載明。

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68437 | LUMIRIX CREAM 15MG/G | 單一成分 | RXILIENT MEDICAL (HONG KONG) LIMITED | 有效 |
| HK-61973 | JAKAVI TAB 5MG | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-61972 | JAKAVI TAB 20MG | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-61974 | JAKAVI TAB 15MG | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-66148 | JAKAVI TABLETS 10MG | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-ruxolitinib-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Ruxolitinib 在資料中有 5 項註冊，其中 5 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | ruxolitinib (as phosphate) | 5 |
| 註冊證持有商 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 4 |
| 註冊證持有商 | RXILIENT MEDICAL (HONG KONG) LIMITED | 1 |
| 製劑類別 | 單一成分 | 5 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 5 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-ruxolitinib-1 -->

## 細胞毒性

預測適應症為腫瘤，此處依標靶藥物類別簡要整理。

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（JAK1/2 抑制劑），非傳統細胞毒性化療藥物 |
| 骨髓抑制風險 | 彙整資料提到需留意血球減少，詳細分級請參考原廠仿單 |
| 致吐性分級 | 請參考原廠仿單 |
| 監測項目 | 請參考原廠仿單（至少應包含血球計數） |
| 處置防護 | 請參考原廠仿單 |

## 安全性考量

- **藥物交互作用**：資料庫共記錄 100 筆，以下僅列出所取得的 20 筆中較重要者。
  - 嚴重（Major）：Clarithromycin、Cobicistat、Deferasirox、Deferiprone、Ibritumomab tiuxetan、Tositumomab、Tositumomab (I-131)、Samarium (153Sm) lexidronam
  - 中等（Moderate）：Dexamethasone、Rosuvastatin、Fenfluramine、Dexfenfluramine、Sibutramine、Troglitazone、Palifermin、Strontium chloride Sr-89

其他安全性資訊（警語、禁忌症）請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測只有模型分數，沒有任何直接研究，機轉連結也只是推測。
- 安全性警語與禁忌症資料缺漏，無法進入安全性篩選。

**若要推進需要：**
- 補齊 JAK 抑制與血管周上皮樣細胞腫瘤（含 mTOR 路徑）的機轉資料，以及完整作用機轉。
- 取得香港仿單的警語與禁忌症。
- 進行針對此疾病的臨床前或病例研究。

**其他候選適應症的參考：**
- 同一份預測清單中，**感染相關噬血症候群**（排名第 9）的證據相對充足。已有兒童與成人的 Ruxolitinib 治療研究、回溯性世代研究、病例報告，以及小鼠模型的機轉研究，證據等級為 L3。目前尚無法確認有 RCT。
- 若要優先評估，建議改以該適應症為主軸另行評估。
- 脂肪肉瘤（排名第 5）僅有 2 篇 JAK-STAT 的前臨床機轉研究，且未證實測試過 Ruxolitinib。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Jakafi (ruxolitinib) prescribing information, Incyte Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f1c82580-87ae-11e0-bc84-0002a5d5c51b) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 5 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 5 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

