---
layout: default
title: Mannitol
parent: 僅模型預測 (L5)
nav_order: 552
evidence_level: L5
indication_count: 9
monitor_inn: "MANNITOL"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "acute pulmonary heart disease", "exercise-induced malignant hyperthermia", "familial periodic paralysis", "hypokalemic periodic paralysis", "congenital multicore myopathy with external ophthalmoplegia", "moderate multiminicore disease with hand involvement", "nephrogenic diabetes insipidus", "central core myopathy"]
last_modified_at: 2026-11-24
description: "Mannitol：預測新適應症為腎因性抗利尿不適當症候群 (NSIAD)（證據等級 L5）。原適應症：知識圖譜記錄的相關用途：充血性心衰竭、腦水腫、眼壓過高、假性腦瘤、顱內高壓、囊性纖維化"
---

# Mannitol
{: .fs-9 }

證據等級: **L5** | 預測適應症: **9** 個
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

## Mannitol：從腦水腫與顱內高壓到腎因性抗利尿不適當症候群
{: .text-alpha }

## 一句話總結

Mannitol（甘露醇）是一種滲透性利尿劑，知識圖譜中記錄的相關用途包括腦水腫、顱內高壓、眼壓過高等。
TxGNN 模型預測它可能對**腎因性抗利尿不適當症候群 (Nephrogenic Syndrome of Inappropriate Antidiuresis, NSIAD)** 有效，
但目前**沒有臨床試驗**，僅有 **1 篇**一般性的低血鈉評估綜述，且該文並未評估甘露醇，因此證據非常薄弱。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜記錄的相關用途：充血性心衰竭、腦水腫、眼壓過高、假性腦瘤、顱內高壓、囊性纖維化（香港許可證未提供核准適應症文字，故無法確認核准範圍） |
| 預測新適應症 | 腎因性抗利尿不適當症候群 (NSIAD) |
| TxGNN 預測分數 | 0.9997 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Mannitol 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Mannitol 經靜脈給藥時，作為一種分子相對較小、主要局限於細胞外間隙的溶質而發揮其滲透性利尿作用。Mannitol 藉由提高腎絲球濾液的滲透壓，阻礙腎小管對水的再吸收，並增加鈉及氯的排泄。」英文原文："Mannitol, when administered intravenously, exerts its osmotic diuretic effect as a solute of relatively small molecular size being largely confined to the extracellular space. Mannitol hinders tubular reabsorption of water and enhances excretion of sodium and chloride by elevating the osmolarity of the glomerular filtrate."（[DailyMed: Osmitrol (mannitol) prescribing information, Baxter Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d914965-7001-45cb-ba51-d7c5964b05bc)，版本日期 2025-08-26；查閱日期 2026-11-19）。已知甘露醇屬於滲透性利尿劑，理論上，滲透負荷可能促進自由水排出，這是此預測唯一可能的機轉連結。

NSIAD 是 V2 受體功能增強所造成的水分滯留與低血鈉。然而甘露醇也可能透過水分位移效應使低血鈉惡化，因此這個連結只是推測，安全方向也不確定。TxGNN 模型（深度學習）的高分可能反映模型學到的相關疾病之間的相似性，不是生物學證據，不能視為療效證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [26706473](https://pubmed.ncbi.nlm.nih.gov/26706473/) | 2016 | Review | European Journal of Internal Medicine | 說明低血鈉評估的十大常見陷阱，強調診斷病因與避免治療不足或過度矯正；並未評估甘露醇 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-21527 | OSMITROL (MANNITOL) INJ 20% "VIAFLEX" | 單一成分 | BAXTER HEALTHCARE LIMITED | 有效 |
| HK-28237 | OSMOFUNDIN IV INFUSION 20% | 複方 | B. BRAUN MEDICAL (HK) LTD | 有效 |
| HK-43086 | NEUROLITE FOR INJ WITH BUFFER VIAL | 複方 | GLOBAL MEDICAL SOLUTIONS HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-mannitol-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Mannitol 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | mannitol | 1 |
| 有效成分組合（註冊名單原文） | mannitol; sorbitol | 1 |
| 有效成分組合（註冊名單原文） | bicisate dihydrochloride; disodium edetate; disodium hydrogen phosphate heptahydrate; mannitol; sodium dihydrogen phosphate monohydrate; stannous chloride | 1 |
| 註冊證持有商 | BAXTER HEALTHCARE LIMITED | 1 |
| 註冊證持有商 | B. BRAUN MEDICAL (HK) LTD | 1 |
| 註冊證持有商 | GLOBAL MEDICAL SOLUTIONS HONG KONG LIMITED | 1 |
| 製劑類別 | 複方 | 2 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-mannitol-1 -->

## 安全性考量

- **知識圖譜中記錄的禁忌關聯（非仿單文字）**：肝衰竭、肝病、肝性腦病變／肝昏迷、無尿、腎功能受損、肺水腫、顱內出血、血小板低下、嗜中性白血球低下、顆粒球缺乏、貧血、紫質症、睡眠呼吸中止症、物質濫用／依賴等。
- **藥物交互作用**：資料庫共查得 100 筆，以下為部分例子：
  - 重大：Amikacin
  - 中度：Lamivudine、Formoterol、Salbutamol、Captopril、Benazepril、Carbamazepine、Citalopram、Dapagliflozin、Canagliflozin 等
  - 輕微：Doxycycline
- **與此預測相關的特別疑慮**：甘露醇的滲透利尿作用可能加重水分與電解質失衡，用於 NSIAD 的安全性方向不明。

完整警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗，唯一的文獻是未評估甘露醇的一般性低血鈉綜述，沒有直接研究此疾病的證據，故證據等級為 L5。
- 機轉上屬推測，且甘露醇可能使低血鈉惡化，安全性方向不明。

**若要推進需要：**
- 取得甘露醇的作用機轉資料與香港仿單中的警語、禁忌。
- 進行針對 NSIAD 的機轉與安全性文獻回顧，並評估對血鈉與水分平衡的影響。
- 若仍有價值，先以前臨床或小型探索性研究驗證，再考慮臨床試驗。

---

### 附註：其他預測適應症的簡要觀察

| 預測適應症 | TxGNN 分數 | 證據 | 觀察 |
|-----------|-----------|------|------|
| 急性肺心病 | 0.9988 | 6 篇間接文獻（含 1977 年高張甘露醇用於 ARDS 的小型臨床研究） | 沒有直接研究此疾病的文獻；甘露醇也可能因容積擴張引發肺水腫（1976 年病例），證據應視為 L5 |
| 運動誘發惡性高熱 | 0.9986 | 無 | 無合理機轉 |
| 家族性週期性麻痺 | 0.9975 | 2 篇文獻 | 僅為病例報告與處置綜述，甘露醇至多作為輔助用途 |
| 低血鉀週期性麻痺 | 0.9972 | 3 篇文獻 | 同上，無對照試驗，不直接治療疾病本身 |
| 腎因性尿崩症 | 0.9970 | 1 篇不相關病例報告 | 甘露醇預期會加重自由水流失，具安全疑慮 |
| 先天性多核心肌病、多小核心病、中央軸空肌病 | 0.9969–0.9971 | 無 | 僅為 TxGNN 模型（深度學習）從相關疾病學到的相似性，不是生物學證據，無支持證據 |

整體而言，上述預測目前都沒有直接研究該疾病的證據，皆建議維持 Hold。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Osmitrol (mannitol) prescribing information, Baxter Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d914965-7001-45cb-ba51-d7c5964b05bc) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

