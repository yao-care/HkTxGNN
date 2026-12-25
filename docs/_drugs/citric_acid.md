---
layout: default
title: Citric Acid
parent: 僅模型預測 (L5)
nav_order: 203
evidence_level: L5
indication_count: 8
monitor_inn: "CITRIC ACID"
predicted_indications: ["stomach disease", "pharyngitis", "acute laryngopharyngitis", "postgastrectomy syndrome", "nasal cavity disease", "papillary conjunctivitis", "blepharoconjunctivitis", "rhinitis"]
last_modified_at: 2026-11-24
description: "Citric Acid：預測新適應症為胃部疾病 (stomach disease)（證據等級 L5）。香港藥劑製品註冊：6 張（有效 6 張）"
---

# Citric Acid
{: .fs-9 }

證據等級: **L5** | 預測適應症: **8** 個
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

## Citric Acid：有機酸類藥物 → 胃部疾病 (stomach disease)
{: .text-alpha }

## 一句話總結

Citric Acid（檸檬酸）是一種有機酸類成分，已有多款含此成分的產品在香港上市。
TxGNN 模型預測它可能對**胃部疾病 (stomach disease)** 有效，
但目前**沒有臨床試驗**，文獻多為間接證據（例如作為 13C-尿素呼氣試驗的輔助用餐），尚無直接顯示其可治療胃部疾病的研究。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 胃部疾病 (stomach disease) |
| TxGNN 預測分數 | 0.9974 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 6 張／共 6 張） |
| 許可證數 | 6 張（有效 6 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 sodium picosulfate, magnesium oxide, and anhydrous citric acid（含 Citric Acid 的複方） 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Magnesium oxide 與 citric acid 在溶液中反應生成 magnesium citrate，後者為一種滲透劑，可使水分滯留於胃腸道內。」英文原文："Magnesium oxide and citric acid react to create magnesium citrate in solution, which is an osmotic agent that causes water to be retained within the gastrointestinal tract."（[DailyMed: Clenpiq (sodium picosulfate, magnesium oxide, and anhydrous citric acid) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e95fff66-4ec0-4001-a727-33e66a5ec7d5)，版本日期 2026-04-15；查閱日期 2026-11-19）。檸檬酸是一種常見的有機酸，常用於口服製劑與泡騰劑，與腸胃道用藥場景相鄰，因此模型預測它與胃部疾病有關聯。

不過，現有文獻中與胃部最直接相關的，是用檸檬酸作為測試餐來提高 13C-尿素呼氣試驗（幽門螺旋桿菌檢測）的準確度。這屬於診斷輔助用途，並非治療效果。其餘文獻涉及一般飲食與營養、幽門螺旋桿菌生理學、胃癌代謝體學、獸醫與動物研究，皆屬間接證據，無法證明檸檬酸能治療胃部疾病。

0.9974 的高分只是計算模型的預測結果，尚無臨床證據佐證。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

以下為與主題較相關的文獻（均無直接評估檸檬酸治療胃部疾病）：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [31505905](https://pubmed.ncbi.nlm.nih.gov/31505905/) | 2019 | 診斷研究 | Gut and liver | 討論檸檬酸測試餐是否有助提高亞洲人群 13C-尿素呼氣試驗的準確度 |
| [30970440](https://pubmed.ncbi.nlm.nih.gov/30970440/) | 2019 | 診斷研究 | Gut and liver | 評估檸檬酸對幽門螺旋桿菌根除後呼氣試驗準確度的影響（萎縮性胃炎高盛行地區） |
| [15854177](https://pubmed.ncbi.nlm.nih.gov/15854177/) | 2005 | 機轉研究 | Aliment Pharmacol Ther | 比較不同有機酸（檸檬酸、蘋果酸、抗壞血酸）對胃內尿素酶活性的影響 |
| [2072799](https://pubmed.ncbi.nlm.nih.gov/2072799/) | 1991 | Review | Med Clin North Am | 消化性潰瘍的飲食與營養；不建議嚴格限制飲食 |
| [9889978](https://pubmed.ncbi.nlm.nih.gov/9889978/) | 1998 | Review | Adv Microb Physiol | 幽門螺旋桿菌的生理與代謝 |
| [35900644](https://pubmed.ncbi.nlm.nih.gov/35900644/) | 2022 | 觀察性研究 | Metabolomics | 韓國人胃癌發病前血清檸檬酸與肉鹼偏高，與鹼性磷酸酶呈負相關 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-09759 | BABY COUGH MIXTURE (PAED SIMPLE LINCT) | 複方 | NATIONAL PHARMACEUTICAL CO LTD | 有效 |
| HK-63415 | CITRAFLEET POWDER FOR ORAL SOLUTION | 複方 | DCH AURIGA (HONG KONG) LIMITED - HEALTHCARE DIVISION | 有效 |
| HK-60968 | PICOPREP POWDER FOR ORAL SOLUTION | 複方 | FERRING PHARMACEUTICALS LTD | 有效 |
| HK-20004 | LEMON FLAVOURED ENO FRUIT SALT | 複方 | HALEON HONG KONG LIMITED | 有效 |
| HK-06461 | BABY COUGH SYRUP WITH ANTIHISTAMINE | 複方 | ATLANTIC PHARMACEUTICAL LIMITED | 有效 |

上表列出其中 5 張（共 6 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-citric_acid-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Citric Acid 在資料中有 6 項註冊，其中 6 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | citric acid; magnesium oxide; sodium picosulfate | 2 |
| 有效成分組合（註冊名單原文） | anise water; citric acid | 1 |
| 有效成分組合（註冊名單原文） | citric acid; sodium bicarbonate; sodium carbonate | 1 |
| 有效成分組合（註冊名單原文） | ammonium chloride; chlorphenamine maleate; citric acid; tolu | 1 |
| 有效成分組合（註冊名單原文） | citric acid; glucose; potassium chloride; sodium bicarbonate; sodium chloride | 1 |
| 註冊證持有商 | NATIONAL PHARMACEUTICAL CO LTD | 1 |
| 註冊證持有商 | DCH AURIGA (HONG KONG) LIMITED - HEALTHCARE DIVISION | 1 |
| 註冊證持有商 | FERRING PHARMACEUTICALS LTD | 1 |
| 註冊證持有商 | HALEON HONG KONG LIMITED | 1 |
| 註冊證持有商 | ATLANTIC PHARMACEUTICAL LIMITED | 1 |
| 註冊證持有商 | 其餘 1 項 | 1 |
| 製劑類別 | 複方 | 6 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 6 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-citric_acid-1 -->

## 安全性考量

- **藥物交互作用**：共查得 15 項交互作用。
  - 重大（Major）：Aluminum hydroxide。
  - 中度（Moderate）：多種氟喹諾酮類及相關抗菌藥，包括 Ciprofloxacin、Levofloxacin、Moxifloxacin、Ofloxacin、Norfloxacin 等，以及 Cinoxacin、Nalidixic acid。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前沒有臨床試驗，文獻僅提供間接證據（診斷輔助、機轉、飲食與營養），沒有直接研究顯示檸檬酸可治療胃部疾病，因此證據等級為 L5，僅有模型預測支持。

**若要推進需要：**
- 取得詳細的作用機轉資料
- 設計並執行直接評估檸檬酸於胃部疾病的臨床前或早期臨床研究
- 取得香港原廠仿單，確認警語、禁忌與適應症文字
- 評估與氟喹諾酮類及含鋁制酸劑併用時的交互作用風險

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Clenpiq (sodium picosulfate, magnesium oxide, and anhydrous citric acid) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e95fff66-4ec0-4001-a727-33e66a5ec7d5) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 6 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

