---
layout: default
title: Rocuronium
parent: 僅模型預測 (L5)
nav_order: 783
drugbank_id: DB00728
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Rocuronium：預測新適應症為偏頭痛 (Migraine Disorder)（證據等級 L5）。原適應症：香港許可證資料未載明核准適應症"
monitor_inn: "Rocuronium"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "cauda equina syndrome", "atrophoderma vermiculata", "ulerythema ophryogenesis", "obsolete neurogenic bladder (disease)", "irritable bowel syndrome", "sciatic neuropathy", "headache disorder"]
---

# Rocuronium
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

## Rocuronium：從神經肌肉阻斷（麻醉輔助）到偏頭痛
{: .text-alpha }

## 一句話總結

Rocuronium 是一種非去極化型神經肌肉阻斷劑，臨床上用於麻醉時的肌肉鬆弛。
TxGNN 模型預測它可能對**偏頭痛 (Migraine Disorder)** 有效，但目前僅有 **1 個無關聯的藥動學臨床試驗**，沒有直接支持的文獻，屬於僅有模型預測的階段。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證資料未載明核准適應症 |
| 預測新適應症 | 偏頭痛 (Migraine Disorder) |
| TxGNN 預測分數 | 0.9990 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 6 張／共 6 張） |
| 許可證數 | 6 張（有效 6 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Rocuronium 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Rocuronium bromide注射劑是一種非去極化神經肌肉阻斷劑，依劑量不同，其起效時間為快速至中等，作用持續時間為中等。其作用機轉為在運動終板競爭膽鹼性受體。」英文原文："Rocuronium bromide injection is a nondepolarizing neuromuscular blocking agent with a rapid to intermediate onset depending on dose and intermediate duration. It acts by competing for cholinergic receptors at the motor end-plate."（[DailyMed: rocuronium bromide prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a18fce42-0f3d-4354-845e-57c37ac3a147)，版本日期 2026-10-01；查閱日期 2026-11-19）。根據已知資訊，Rocuronium 是競爭性拮抗神經肌肉接合處菸鹼型乙醯膽鹼受體的神經肌肉阻斷劑，在麻醉中用於肌肉鬆弛。

**坦白說，這個預測的合理性很低。** 偏頭痛的病理機轉涉及 CGRP、三叉神經血管活化與皮質擴散性抑制，Rocuronium 與這些路徑沒有已知的關聯。高分（0.9990）來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而不是生物學證據。肉毒桿菌毒素抑制突觸前乙醯膽鹼釋放，機轉與 Rocuronium 不同。

排名前 10 的其他預測（如腦幹先兆偏頭痛、馬尾症候群、腸躁症、坐骨神經病變等）同樣沒有臨床試驗或文獻支持，也缺乏合理的機轉連結。

---

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT01431326](https://clinicaltrials.gov/study/NCT01431326) | N/A | 完成 | 3520 | 兒童標準照護下多種缺乏研究藥物的藥動學研究，Rocuronium 只是其中之一，並未評估偏頭痛療效（相關性：低） |

---

## 文獻證據

目前無針對偏頭痛的相關文獻。

與較廣泛的「頭痛疾患」相關的兩篇文獻，僅屬麻醉情境，不支持再利用假說：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [23812022](https://pubmed.ncbi.nlm.nih.gov/23812022/) | 2014 | 臨床研究 | J ECT | 比較 succinylcholine 與 rocuronium-sugammadex 對電痙攣治療後肌痛與頭痛的影響，屬於處置副作用情境，並非頭痛治療 |
| [24196089](https://pubmed.ncbi.nlm.nih.gov/24196089/) | 2013 | 病例報告 | Pediatr Emerg Care | 顱內壓升高兒童的快速順序插管麻醉案例，與頭痛治療無關 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-67201 | ROCURONIUM BROMIDE SOLUTION FOR INJECTION/INFUSION 50MG/5ML | 單一成分 | MAIN LIFE CORP LTD | 有效 |
| HK-64818 | ROCURONIUM KABI SOLUTION FOR INJECTION/INFUSION 50MG/5ML | 單一成分 | FRESENIUS KABI HONG KONG LIMITED | 有效 |
| HK-59706 | ROCURONIUM SOLUTION FOR INJ 10MG/ML | 單一成分 | MEKIM LTD | 有效 |
| HK-67000 | ROCURONIUM B. BRAUN SOLUTION FOR INJECTION/INFUSION 50MG/5ML | 單一成分 | B. BRAUN MEDICAL (HK) LTD | 有效 |
| HK-67219 | ROCURONIUM BROMIDE KALCEKS SOLUTION FOR INJECTION/INFUSION 50MG/5ML | 單一成分 | SB PHARMA LIMITED | 有效 |

上表列出其中 5 張（共 6 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-rocuronium-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Rocuronium 在資料中有 6 項註冊，其中 6 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | rocuronium bromide | 6 |
| 註冊證持有商 | MAIN LIFE CORP LTD | 1 |
| 註冊證持有商 | FRESENIUS KABI HONG KONG LIMITED | 1 |
| 註冊證持有商 | MEKIM LTD | 1 |
| 註冊證持有商 | B. BRAUN MEDICAL (HK) LTD | 1 |
| 註冊證持有商 | SB PHARMA LIMITED | 1 |
| 註冊證持有商 | 其餘 1 項 | 1 |
| 製劑類別 | 單一成分 | 6 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 6 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-rocuronium-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共收錄 73 筆交互作用。其中列為**嚴重 (Major)** 的包括：
  - Paromomycin
  - Kanamycin
  - Neomycin

  這些胺基糖苷類抗生素可能增強神經肌肉阻斷作用。
- **中度 (Moderate)** 交互作用包括：
  - 四環素類（Doxycycline、Tetracycline、Minocycline）
  - 皮質類固醇（Hydrocortisone、Dexamethasone、Betamethasone、Prednisone、Triamcinolone）
  - Amphotericin B
  - 鎂鹽（硫酸鎂、氯化鎂）
  - Vancomycin
  - Mannitol
  - Metoclopramide
- 另有輕度 (Minor) 交互作用，例如 Ranitidine。

其餘警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自模型分數，沒有任何針對偏頭痛的臨床試驗或文獻，唯一的試驗是無關的兒童藥動學研究。
- 機轉上缺乏合理連結，且 Rocuronium 會造成全身性肌肉麻痺，需要呼吸支持，不適合作為偏頭痛等慢性疾病的治療。

**若要推進需要：**
- 先釐清 Rocuronium 的詳細作用機轉，並檢視 TxGNN 模型（深度學習）預測的依據與限制。
- 取得偏頭痛相關的前臨床或機轉證據，目前不建議投入臨床開發。
- 補齊香港仿單的核准適應症、警語與禁忌症資料。
- 若確實要探索，應優先考慮已有證據的神經肌肉作用藥物（如肉毒桿菌毒素），而非 Rocuronium。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: rocuronium bromide prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a18fce42-0f3d-4354-845e-57c37ac3a147) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 6 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

