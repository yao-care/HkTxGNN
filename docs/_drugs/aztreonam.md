---
layout: default
title: Aztreonam
parent: 僅模型預測 (L5)
nav_order: 92
evidence_level: L5
indication_count: 10
monitor_inn: "AZTREONAM"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "Ureaplasma urethritis", "gonococcal urethritis", "blood group incompatibility", "premalignant hematological system disease", "epiglottitis", "monoclonal gammopathy", "xanthogranulomatous pyelonephritis"]
last_modified_at: 2026-11-24
description: "Aztreonam：預測新適應症為高澱粉酶血症 (hyperamylasemia)（證據等級 L5）。原適應症：香港許可證未載明適應症文字"
---

# Aztreonam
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

## Aztreonam：從尿路感染等革蘭氏陰性菌感染到高澱粉酶血症
{: .text-alpha }

## 一句話總結

Aztreonam 是單環 β-內醯胺（monobactam）類抗生素，知識圖譜中記錄它與尿路感染、綠膿桿菌感染、腹膜炎、大腸桿菌感染等感染性疾病有關。
TxGNN 模型（深度學習）預測它可能對**高澱粉酶血症 (hyperamylasemia)** 有效，但目前**沒有任何臨床試驗或文獻**支持，機轉上也不合理；這個分數可能只反映模型學到的相關疾病之間的相似性，並非生物學證據。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證未載明適應症文字；知識圖譜記錄的相關疾病為尿路感染、綠膿桿菌感染、腹膜炎、鼻硬結症、大腸桿菌感染、子宮內膜炎（僅為知識圖譜關聯，非核准適應症） |
| 預測新適應症 | 高澱粉酶血症 (hyperamylasemia) |
| TxGNN 預測分數 | 0.9973 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Aztreonam 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Aztreonam 是一種殺菌劑，藉由抑制細菌細胞壁合成而發揮作用。在革蘭氏陰性菌及革蘭氏陽性菌的某些 β-內醯胺酶（包括青黴素酶及頭孢菌素酶）存在下，Aztreonam 仍具有活性。」英文原文："Aztreonam is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis. Aztreonam has activity in the presence of some beta-lactamases, both penicillinases and cephalosporinases, of Gram-negative and Gram-positive bacteria."（[DailyMed: aztreonam prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d4500795-3b07-4a7d-b432-73cafbb3dbc6)，版本日期 2024-06-03；查閱日期 2026-11-19）。就已知資訊，Aztreonam 是單環 β-內醯胺類抗生素，作用方式是結合細菌的 PBP-3 而抑制細胞壁合成，只對需氧的革蘭氏陰性菌有效。

高澱粉酶血症是血液生化指標的異常，不是感染性疾病。抗菌藥物對它沒有已知的直接作用，兩者之間找不到合理的機轉連結。

TxGNN 分數雖然很高（0.9973），但這個分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，並非生物學證據，沒有任何臨床或文獻佐證。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin hk-lt-20261225-aztreonam-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Aztreonam 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01499277](https://clinicaltrials.gov/study/NCT01499277) | Evaluation of Ceftaroline Fosamil Versus Vancomycin Plus Aztreonam in the Treatment of Patients With Skin Infections | Phase 3 | Completed | 802 | Research Site | 2012-05 – 2015-01 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-aztreonam-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68891 | EMBLAVEO POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 1.5G/0.5G | 複方 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

說明：
- 本報告所用資料的許可證張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表。
- 該產品的規格（1.5G/0.5G）顯示它可能含兩種成分，因此不能用這張許可證來描述 Aztreonam 單一成分的核准或上市情形。
- 許可證資料未提供適應症文字，所以無法由此確認任何已核准用途。

<!-- review:begin hk-lic-20261201s-aztreonam-1 -->

> **查核更正（2026-12-01）**：原文為「本報告所用資料只有 1 張許可證，狀態為有效。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-aztreonam-1 -->

<!-- review:begin hk-lf-20261225-aztreonam-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Aztreonam 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | avibactam (as sodium); aztreonam | 1 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 1 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-aztreonam-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（來自知識圖譜，不是仿單內容）：腎臟疾病、輸尿管積膿、肝臟疾病、膽囊疾病、困難梭狀芽孢桿菌結腸炎、新生兒壞死性腸炎、支氣管疾病。實際禁忌症請以原廠仿單為準。
- **藥物交互作用**：共查到 27 筆，以下為資料中列出的主要項目。
  - 中度：Picosulfuric acid、Dicoumarol、Warfarin。使用抗凝血劑時，建議留意凝血功能。
  - 嚴重度未分級：Pantoprazole、Omeprazole、Lansoprazole、Morphine、Vancomycin、Hydrocortisone、Dexamethasone、Ondansetron、Metronidazole、Amphotericin B、Acetylsalicylic acid、Heparin、Salbutamol、Fluconazole、Tacrolimus、Amikacin、Acyclovir 等。

其餘安全性資訊（警語、官方禁忌症）請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 高澱粉酶血症沒有任何臨床試驗或文獻，機轉上也不合理，證據等級僅為 L5。
- 同批預測中，有些候選疾病有間接證據，例如淋病性尿道炎有 1980 年代的單劑治療研究和 2020 年的單臂試驗。這類屬於可再研究的問題，而不是本項預測的證據。

**若要推進需要：**
- 確認這項預測是否只是模型從相關疾病學到的相似性，而非生物學證據；若有生物學上的合理假說，需先提出明確的機轉依據。
- 取得原廠仿單，確認警語、禁忌症與核准適應症，並釐清 HK-68891 是單方還是複方。
- 若要評估其他預測，優先考慮有間接文獻的感染性疾病（如淋病性尿道炎），並注意其抗藥性報告與現行治療指引。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: aztreonam prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d4500795-3b07-4a7d-b432-73cafbb3dbc6) |
| 2026-12-01 | 「只有 1 張、狀態有效」→ 指向快速總覽與許可證表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

