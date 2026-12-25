---
layout: default
title: Vortioxetine
parent: 僅模型預測 (L5)
nav_order: 942
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "VORTIOXETINE"
predicted_indications: ["neurotic disorder", "benign paroxysmal torticollis of infancy"]
description: "Vortioxetine：預測新適應症為神經症 (neurotic disorder)（證據等級 L5）。香港藥劑製品註冊：3 張（有效 3 張）"
---

# Vortioxetine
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

## Vortioxetine: 神經症 (neurotic disorder)
{: .text-alpha }

> 說明：本報告依規定以 `predicted_indications[0]`（排名第 1，neurotic disorder）作為主要分析對象，並在最後補充其他預測適應症的比較。

---

## 一句話總結

Vortioxetine 是一種多重作用機轉的抗憂鬱藥，原本用於單極性憂鬱症、重度憂鬱症與焦慮症。
TxGNN 模型預測它可能對 **神經症 (Neurotic Disorder)** 有效，但目前**沒有相關臨床試驗**，只有 **1 篇**屬個案報告性質的文獻，證據僅停留在模型預測層級。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 神經症 (neurotic disorder) |
| TxGNN 預測分數 | 0.9924 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Vortioxetine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Vortioxetine 抗憂鬱作用的機轉尚未完全明瞭，但一般認為與其透過抑制血清素（5-HT）再回收而增強中樞神經系統（CNS）內血清素活性有關。其亦具有數種其他活性，包括 5-HT3 受體拮抗作用及 5-HT1A 受體促效作用。」英文原文："The mechanism of the antidepressant effect of vortioxetine is not fully understood, but is thought to be related to its enhancement of serotonergic activity in the CNS through inhibition of the reuptake of serotonin (5-HT). It also has several other activities including 5-HT3 receptor antagonism and 5-HT1A receptor agonism."（[DailyMed: Trintellix (vortioxetine) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bd0107e5-1cb9-4b40-a6af-fa65fcbe6b4e)，版本日期 2026-04-23；查閱日期 2026-11-19）。根據文獻中的一般描述，vortioxetine 具多重血清素作用：抑制血清素轉運體 (SERT)，並調節 5-HT1A、5-HT1B、5-HT3、5-HT7 等受體。這些作用在重度憂鬱症中已有充分證據。

「神經症」是一個過時且範圍很廣的診斷類別，與憂鬱症、焦慮症高度重疊，而這兩者已在 vortioxetine 的原適應症內。TxGNN 的高分很可能反映的是疾病分類上的語意接近，而非獨立的療效證據。

因此，這項預測的合理性主要來自與既有適應症的重疊。針對「神經症」本身，目前沒有機轉或臨床上的直接證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [31006795](https://pubmed.ncbi.nlm.nih.gov/31006795/) | 2019 | Review（內容為個案報告） | Zhurnal nevrologii i psikhiatrii imeni S.S. Korsakova | 神經症性憂鬱病例；建議以抗憂鬱藥結合心理治療（認知行為治療）的整合方式治療，並未專門評估 vortioxetine |

---

<!-- review:begin hk-lt-20261225-vortioxetine-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Vortioxetine 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01255787](https://clinicaltrials.gov/study/NCT01255787) | Efficacy and Safety Study of Vortioxetine (Lu AA21004) for Treatment of Major Depressive Disorder | Phase 2/3 | Completed | 600 | Hong Kong | 2010-11 – 2012-04 |
| [NCT03485274](https://clinicaltrials.gov/study/NCT03485274) | Substance Misuse To Psychiatric Disorders for Cannabis | Phase 2/3 | Completed | 37 | Queen Mary Hospital | 2018-07-25 – 2023-04-30 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-vortioxetine-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-63599 | BRINTELLIX TABLETS 20MG | 單一成分 | Lundbeck HK Limited | 有效 |
| HK-63600 | BRINTELLIX TABLETS 10MG | 單一成分 | Lundbeck HK Limited | 有效 |
| HK-63601 | BRINTELLIX TABLETS 5MG | 單一成分 | Lundbeck HK Limited | 有效 |

<!-- licenses:end -->

上表所列許可證皆為單一成分製劑，持證商為 Lundbeck HK Limited。

<!-- review:begin hk-lic-20261201s-vortioxetine-1 -->

> **查核更正（2026-12-01）**：原文為「三張許可證皆為單一成分、有效狀態，持證商為 Lundbeck HK Limited。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-vortioxetine-1 -->

---

<!-- review:begin hk-lf-20261225-vortioxetine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Vortioxetine 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | vortioxetine (as hydrobromide) | 3 |
| 註冊證持有商 | Lundbeck HK Limited | 3 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-vortioxetine-1 -->

## 安全性考量

- **藥物交互作用**：已查詢到 100 筆交互作用紀錄，以下為其中的主要項目（資料顯示前 20 筆）：
  - **嚴重 (Major)**：Bupropion、Lorcaserin、Diethylpropion、Dolasetron、Palonosetron、Phentermine
  - **中度 (Moderate)**：Morphine、Acetylsalicylic acid（阿斯匹靈）、Dexamethasone、Chlorpropamide、Glimepiride、多種胰島素（aspart、degludec、detemir、glargine、glulisine）、Picosulfuric acid、Sodium sulfate、Polyethylene glycol、Eliglustat
- 另依預測資料所述，vortioxetine 在年輕族群有自殺意念相關的黑框警語，且未確立兒童使用的安全性。

其餘警語與禁忌症資料，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 神經症是過時的寬泛診斷類別，TxGNN 高分很可能來自與憂鬱症、焦慮症的本體論重疊，並非獨立證據。目前無臨床試驗，僅 1 篇個案性質文獻，證據等級為 L5。

**若要推進需要：**
- 釐清「神經症」在現行診斷標準（如 DSM-5 / ICD-11）中對應的具體疾病，改以明確的焦慮或憂鬱亞型作為研究目標
- 取得香港仿單的警語、禁忌症與核准適應症文字
- 補齊作用機轉資料
- 針對目標族群設計對照試驗

---

## 附錄：其他預測適應症比較

| 排名 | 預測適應症 | TxGNN 分數 | 證據等級 | 建議 | 說明 |
|------|-----------|-----------|---------|------|------|
| 4 | 嬰兒良性陣發性斜頸 | 0.9907 | L5 | Hold | 無可辨識的機轉連結，無試驗與文獻，此分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病學到的相似性，而非生物學證據，且嬰兒族群有安全疑慮 |

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Trintellix (vortioxetine) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bd0107e5-1cb9-4b40-a6af-fa65fcbe6b4e) |
| 2026-12-01 | 「三張皆單一成分、有效」→「上表所列皆為單一成分」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

