---
layout: default
title: Deoxycholic Acid
parent: 僅模型預測 (L5)
nav_order: 257
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-15
monitor_inn: "DEOXYCHOLIC ACID"
predicted_indications: ["autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome", "brain small vessel disease 1 with or without ocular anomalies", "diabetic nephropathy"]
description: "Deoxycholic Acid：預測新適應症為Autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome（證據等級 L5）。香港藥劑製品註冊：2 張（有效 1 張）"
---

# Deoxycholic Acid
{: .fs-9 }

證據等級: **L5** | 預測適應症: **3** 個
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

## Deoxycholic Acid: Autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome
{: .text-alpha }

## 一句話總結

Deoxycholic Acid（去氧膽酸）是一種次級膽酸，在香港以注射劑（BELKYRA）及口服錠劑（ENZYPLEX）形式上市，但目前取得的資料中沒有記載原核准適應症。
TxGNN 模型預測排名最高的新適應症為極罕見的遺傳性血管疾病，但其中最具生物學合理性的是**糖尿病腎病變 (Diabetic Nephropathy)**。
目前有 **0 個臨床試驗**和 **4 篇間接相關文獻**（皆為前臨床或觀察性研究，沒有一篇直接測試去氧膽酸），整體證據仍屬模型預測階段。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome |
| TxGNN 預測分數 | 0.9949 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 2 張） |
| 許可證數 | 2 張（有效 1 張） |
| 建議決策 | Hold |

> 說明：TxGNN 排名第 1、第 2 的預測分別為「常染色體顯性家族性血尿－視網膜小動脈迂曲－攣縮症候群」（0.9949）與「腦小血管病 1 型（伴或不伴眼部異常）」（0.9949），兩者均無任何臨床試驗或文獻，也無法建立機轉關聯，建議皆為 Hold。以下以糖尿病腎病變為主要評估對象，因為它是唯一有可供討論之文獻的預測。

## 為什麼這個預測合理？

根據美國 FDA 核准的 Deoxycholic Acid 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「KYBELLA為一種細胞溶解性藥物，當注射至頦下脂肪時（用於伴有頦下脂肪所致中度至重度凸出或飽滿的患者），可物理性破壞細胞膜而導致細胞溶解。」英文原文："KYBELLA is a cytolytic drug, which when injected into submental fat - in patients with moderate to severe convexity or fullness associated with submental fat - physically destroys the cell membrane causing lysis."（[DailyMed: Kybella (deoxycholic acid) prescribing information, Kythera Biopharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fe431ed4-ea6f-4e99-b4bc-ec25ae7b8553)，版本日期 2026-09-11；查閱日期 2026-11-19）。已知去氧膽酸是一種次級膽酸，注射於皮下可用於溶解脂肪（BELKYRA 為其注射劑型），但其在糖尿病腎病變上的直接機轉並未被證實。

間接的生物學合理性來自膽酸訊號：糖尿病腎病變患者的膽酸代謝出現改變，而膽酸訊號（如 FXR/TGR5 路徑）在前臨床模型中與腎臟保護有關。檢索到的 4 篇文獻都在描述膽酸譜變化或調節膽酸的介入（腸道菌相調節、relaxin、奈米顆粒遞送、代謝體學分析），從標題看，沒有一篇是以去氧膽酸作為治療藥物進行測試。

此外，去氧膽酸作為注射劑使用時屬局部給藥，若要用於腎臟疾病，全身暴露量與腎臟效應需另行評估。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

以下為糖尿病腎病變預測的相關文獻（皆為間接證據，非去氧膽酸的直接研究）：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [39384774](https://pubmed.ncbi.nlm.nih.gov/39384774/) | 2024 | 觀察性（世代／代謝體學） | Nutrition & Diabetes | 糖尿病腎病變患者的膽酸代謝隨疾病進展呈階段性改變 |
| [36996678](https://pubmed.ncbi.nlm.nih.gov/36996678/) | 2023 | 前臨床（STZ 誘導糖尿病小鼠） | Biomedicine & Pharmacotherapy | Relaxin 具腎臟保護作用，同時伴隨膽酸濃度上升 |
| [33378964](https://pubmed.ncbi.nlm.nih.gov/33378964/) | 2021 | 前臨床（動物模型） | Biomedicine & Pharmacotherapy | 中藥顆粒劑 QiDiTangShen 調節腸道菌相並改善糖尿病腎病變小鼠的膽酸譜 |
| [38377553](https://pubmed.ncbi.nlm.nih.gov/38377553/) | 2024 | 前臨床（奈米顆粒） | ACS Biomaterials Science & Engineering | 以腸道吸收的奈米顆粒降低氧化壓力與血管收縮，用於治療糖尿病腎病變 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-65660 | BELKYRA SOLUTION FOR INJECTION 20MG/2ML | 單一成分 | ALLERGAN HONG KONG LIMITED | 已註銷 |
| HK-06544 | ENZYPLEX TAB | 複方 | UNAM CORPORATION LTD | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-deoxycholic_acid-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Deoxycholic Acid 在資料中有 2 項註冊，其中 1 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | amylase; calcium pantothenate; cyanocobalamin; deoxycholic acid; lipase; nicotinamide; protease; pyridoxine hydrochloride; riboflavin; simeticone; thiamine nitrate | 1 |
| 註冊證持有商 | UNAM CORPORATION LTD | 1 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-deoxycholic_acid-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共查得 67 筆交互作用，以下為部分中度（Moderate）等級項目，主要集中於抗凝血、抗血小板與溶栓藥物，可能增加出血風險：
  - Acetylsalicylic acid（阿斯匹靈）
  - Clopidogrel
  - Apixaban
  - Fondaparinux
  - Dalteparin
  - Alteplase
  - Abciximab
  - Cilostazol
  - 另有 Ibritumomab tiuxetan、Tositumomab 等放射免疫治療藥物

警語與禁忌症資料目前缺乏，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 三個預測的證據等級皆為 L5，沒有任何臨床試驗，也沒有直接測試去氧膽酸的文獻。
- 糖尿病腎病變雖有膽酸訊號的間接合理性，但仍僅是預測加關聯性證據；前兩名的罕見血管疾病則完全無法建立機轉關聯。
- 此外，目前缺少作用機轉、原核准適應症與仿單安全性資料，無法進行安全性篩選。

**若要推進需要：**
- 取得香港衛生署仿單，補齊核准適應症、警語與禁忌症
- 補充 DrugBank 的作用機轉資料，釐清去氧膽酸與 FXR/TGR5 等路徑的關聯
- 進行去氧膽酸（而非其他膽酸或介入）在糖尿病腎病變細胞或動物模型中的前臨床驗證
- 評估局部注射與口服劑型的全身暴露量與腎臟安全性
- 在上述資料補齊前，不建議投入罕見血管疾病預測的後續研究

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Kybella (deoxycholic acid) prescribing information, Kythera Biopharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fe431ed4-ea6f-4e99-b4bc-ec25ae7b8553) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

