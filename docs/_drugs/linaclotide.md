---
layout: default
title: Linaclotide
parent: 僅模型預測 (L5)
nav_order: 531
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "LINACLOTIDE"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "insomnia (disease)"]
description: "Linaclotide：預測新適應症為馬尾症候群 (cauda equina syndrome)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Linaclotide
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

## Linaclotide: 馬尾症候群 (cauda equina syndrome)
{: .text-alpha }

## 一句話總結

Linaclotide 是一種鳥苷酸環化酶-C（GC-C）促效劑，原本用於腸躁症（irritable bowel syndrome）等腸胃道疾病。
TxGNN 模型預測它可能對**馬尾症候群（Cauda Equina Syndrome）**有效，但目前**沒有任何臨床試驗或文獻**支持，僅為模型預測，且機轉上缺乏合理連結。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 馬尾症候群 (cauda equina syndrome) |
| TxGNN 預測分數 | 0.9996 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Linaclotide 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Linaclotide 在結構上與人類 guanylin 及 uroguanylin 相關，並作為鳥苷酸環化酶-C（GC-C）促效劑發揮作用。Linaclotide 及其活性代謝物均與 GC-C 結合，並在腸道上皮的管腔表面局部發揮作用。」英文原文："Linaclotide is structurally related to human guanylin and uroguanylin and functions as a guanylate cyclase-C (GC-C) agonist. Both linaclotide and its active metabolite bind to GC-C and act locally on the luminal surface of the intestinal epithelium."（[DailyMed: Linzess (linaclotide) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d09771d-69da-4c9d-92b6-74374ffa130f)，版本日期 2026-10-10；查閱日期 2026-11-19）。Linaclotide 屬於 GC-C 促效劑，可提高細胞內外 cGMP 濃度，作用集中在腸道局部，全身吸收極低。

馬尾症候群是腰薦神經根受壓迫造成的神經學急症，與 linaclotide 的作用路徑沒有已知關聯。此分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據。

Linaclotide 至多可能緩解此類病人繼發的便秘症狀，無法處理神經壓迫或神經損傷本身。因此這項預測的合理性偏低，不宜視為真正的藥物再利用機會。

### 其他預測適應症（供參考）

| 排名 | 預測疾病 | 預測分數 | 評估 |
|------|---------|---------|------|
| 2 | 神經性膀胱（ontology 已標示為過時術語） | 0.9989 | 無直接機轉連結，無試驗與文獻；建議先對應到現行術語（如神經性下泌尿道功能障礙）再評估 |
| 3 | 失眠 (Insomnia) | 0.9951 | 全身暴露極低，中樞作用不太可能；若有關聯，也只是腸道症狀改善後的間接效果 |

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-64139 | LINZESS CAPSULES 290MCG | 單一成分 | ASTRAZENECA HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-linaclotide-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Linaclotide 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | linaclotide | 1 |
| 註冊證持有商 | ASTRAZENECA HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-linaclotide-1 -->

## 安全性考量

- **藥物交互作用**：已查詢到 56 筆交互作用，以下列出主要的中度項目：
  - Levonorgestrel（中度）
  - Ethinylestradiol（中度）
  - Norethisterone（中度）
  - Levothyroxine（中度）
  - Thyroid, porcine（中度）
  - 其餘多為輕度，涉及 PPI（如 rabeprazole、esomeprazole）、NSAID（如 ibuprofen、diclofenac、ketorolac）及各類瀉劑（如 bisacodyl、docusate、polyethylene glycol）

主要警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自模型，沒有任何臨床試驗或文獻佐證，證據等級為 L5。
- 機轉上，linaclotide 局部作用於腸道、全身暴露極低，與馬尾症候群的神經壓迫病理沒有合理連結。

**若要推進需要：**
- 取得香港仿單的警語與禁忌症，並補齊作用機轉資料
- 釐清模型高分的來源（例如是否由神經性腸道或膀胱表型驅動）
- 若有臨床興趣，將目標改為「馬尾症候群繼發便秘」這類症狀性適應症，並做系統性文獻檢索
- 神經性膀胱需先對應到現行疾病術語後再重新評估

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Linzess (linaclotide) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d09771d-69da-4c9d-92b6-74374ffa130f) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

