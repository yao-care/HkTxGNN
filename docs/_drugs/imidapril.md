---
layout: default
title: Imidapril
parent: 僅模型預測 (L5)
nav_order: 461
drugbank_id: DB11783
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "Imidapril"
predicted_indications: ["pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "malignant hypertensive renal disease", "Braddock syndrome"]
description: "Imidapril：預測新適應症為原因不明的多因素肺高壓 (pulmonary hypertension with unclear multifactorial mechanism)（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Imidapril
{: .fs-9 }

證據等級: **L5** | 預測適應症: **4** 個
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

## Imidapril: 原因不明的多因素肺高壓 (pulmonary hypertension with unclear multifactorial mechanism)
{: .text-alpha }

## 一句話總結

Imidapril 是一種 ACE 抑制劑（血管收縮素轉換酶抑制劑），原本用於治療高血壓。
TxGNN 模型預測它可能對**肺高壓（pulmonary hypertension with unclear multifactorial mechanism）**有效，
但目前**沒有任何臨床試驗或文獻**支持，僅屬於模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 原因不明的多因素肺高壓 (pulmonary hypertension with unclear multifactorial mechanism) |
| TxGNN 預測分數 | 0.9978 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

Imidapril 是 ACE 抑制劑前驅藥，在體內轉換為活性代謝物 imidaprilat，
可減少血管收縮素 II 的生成並降低血管阻力。這與肺血管張力及血管重塑之間存在合理的生物學關聯。
ChEMBL（EMBL-EBI）收錄的 Imidapril 作用機轉（非官方翻譯）：「血管收縮素轉化酶抑制劑」。英文原文："Angiotensin-converting enzyme inhibitor"（[ChEMBL CHEMBL317094 (imidapril): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL317094)，CC BY-SA 3.0；查閱日期 2026-11-19）。

TxGNN 其他排名較高的預測還包括：

| 排名 | 預測疾病 | 分數 | 評析 |
|------|---------|------|------|
| 2 | 缺氧或肺部疾病所致肺高壓 | 0.9978 | 高分可能來自共用的「高血壓」本體詞彙，而非已驗證的肺部機轉；全身性降壓藥也可能惡化缺氧肺病患者的氣體交換或血行動力學，需謹慎 |
| 3 | 惡性高血壓性腎病 | 0.9976 | ACE 抑制對高血壓腎病在類別層級合理，且與原適應症接近；但惡性高血壓屬急症，通常使用注射藥物處理 |
| 5 | Braddock 症候群 | 0.9970 | 無法從現有資料建立明確機轉連結，此分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病間相似性，而非生物學證據 |

整體而言，這些預測都只是計算結果與藥物類別層級的推論，並無 imidapril 專屬的臨床資料。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-51394 | TANATRIL TAB 5MG | 單一成分 | PRIMAL CHEMICAL CO LTD | 有效 |
| HK-51393 | TANATRIL TAB 10MG | 單一成分 | PRIMAL CHEMICAL CO LTD | 有效 |

<!-- licenses:end -->

上表所列許可證均為單一成分製劑，持有者為 PRIMAL CHEMICAL CO LTD。

<!-- review:begin hk-lic-20261201s-imidapril-1 -->

> **查核更正（2026-12-01）**：原文為「兩張許可證均為單一成分製劑，狀態有效，」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-imidapril-1 -->

<!-- review:begin hk-lf-20261225-imidapril-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Imidapril 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | imidapril hydrochloride | 2 |
| 註冊證持有商 | PRIMAL CHEMICAL CO LTD | 2 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-imidapril-1 -->

## 安全性考量

- **藥物交互作用**：目前資料僅顯示 imidapril 的藥理靶點為 ACE（血管收縮素轉換酶），未列出具體的藥物間交互作用等級。
- **類別層級提醒**：ACE 抑制劑在雙側腎動脈狹窄或單一腎臟的患者，可能誘發急性腎衰竭；用於缺氧性肺病患者時，也需留意血行動力學變化。

其餘警語與禁忌症資料，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 所有預測適應症都只有模型分數，沒有臨床試驗或文獻支持（證據等級 L5）。
- ACE 抑制劑在肺高壓中並未顯示一致的療效，且部分情境（缺氧性肺病、腎血管性疾病）存在安全疑慮。

**若要推進需要：**
- 取得香港衛生署仿單，確認核准適應症、警語與禁忌症
- 補充詳細的作用機轉（MOA）資料
- 進行系統性文獻與臨床試驗檢索，確認 imidapril 或同類 ACE 抑制劑在肺高壓中的證據
- 優先評估與原適應症較接近的預測（如高血壓性腎病），並釐清肺高壓的亞型與目標族群
- 建立前臨床或小型探索性研究，驗證肺血管層面的機轉假說

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL317094 (imidapril): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL317094) |
| 2026-12-01 | 「兩張…狀態有效」→「上表所列均為單一成分」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

