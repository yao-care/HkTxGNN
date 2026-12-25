---
layout: default
title: Cycloserine
parent: 僅模型預測 (L5)
nav_order: 235
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "CYCLOSERINE"
predicted_indications: ["irritable bowel syndrome", "acne (disease)", "gastroparesis (disease)", "conjunctivitis", "insomnia (disease)", "pharyngitis", "nasal cavity disease"]
description: "Cycloserine：預測新適應症為腸躁症 (irritable bowel syndrome)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Cycloserine
{: .fs-9 }

證據等級: **L5** | 預測適應症: **7** 個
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

## Cycloserine: 腸躁症 (irritable bowel syndrome)
{: .text-alpha }

## 一句話總結

Cycloserine 是二線抗結核藥物，原本用於肺結核治療。
TxGNN 模型預測它可能對**腸躁症 (Irritable Bowel Syndrome)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 腸躁症 (irritable bowel syndrome) |
| TxGNN 預測分數 | 0.9995 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Cycloserine 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Cycloserine的抗菌活性源自其抑制革蘭氏陽性及革蘭氏陰性菌敏感菌株的細胞壁合成。」英文原文："The antibacterial activity of Cycloserine results from inhibition of cell-wall synthesis in susceptible strains of gram-positive and gram-negative bacteria."（[DailyMed: cycloserine prescribing information, Dr. Reddys Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8e7e2665-7a3d-3f54-9f92-5fe845f02ef9)，版本日期 2024-07-30；查閱日期 2026-11-19）。根據已知資訊，Cycloserine 是 D-alanine 的類似物，可抑制細菌細胞壁合成（作用於 alanine racemase 與 D-alanine ligase），同時也是 NMDA 受體 glycine 位點的部分促效劑。

腸躁症與肺結核在疾病性質上差異很大。若要建立關聯，只能推測可能透過腦腸軸或 NMDA 訊號傳遞，但目前沒有任何試驗或文獻佐證。高分預測僅是計算結果，不能視為已有機轉支持。

其他分數同樣很高的預測（痤瘡、胃輕癱、結膜炎、失眠、咽炎、鼻腔疾病）也都缺乏實質證據。其中**失眠**的文獻方向甚至相反：有病例報告指出 cycloserine 會**引起**失眠與精神症狀（PMID 36712725），所以該預測可能反映的是不良反應關聯，而非治療潛力。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-45697 | CYCLOSERINE CAP 250MG (THAI MEIJI) | 單一成分 | MAIN LIFE CORP LTD | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-cycloserine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Cycloserine 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | cycloserine | 1 |
| 註冊證持有商 | MAIN LIFE CORP LTD | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-cycloserine-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（非仿單內容，僅供參考）：癲癇、焦慮症、神經症、輕鬱症、腎臟疾病、輸尿管積膿、精神病、類精神分裂症、思覺失調情感障礙、一般精神疾患、物質濫用/依賴、維生素 B12 缺乏、巨母紅血球性貧血、鐵粒幼細胞性貧血。
- **藥物交互作用**（共 11 筆）：
  - 嚴重等級：Bupropion、Ethanol（酒精）、Iohexol、Iopamidol
  - 中度等級：Picosulfuric acid、Polyethylene glycol (3350 含電解質)、Sodium sulfate、Caffeine、Dicoumarol、Warfarin、Lindane
- 此外，文獻顯示 cycloserine 有明顯的神經精神毒性（如失眠、精神症狀）。

正式的警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 所有預測適應症都只有模型分數，沒有臨床試驗支持，證據等級為 L5。
- 此藥具神經精神毒性與多項嚴重藥物交互作用，在沒有任何療效訊號的情況下，不宜推進。

**若要推進需要：**
- 補齊作用機轉資料與香港仿單的警語、禁忌資訊。
- 針對腸躁症進行機轉與前臨床研究，評估 NMDA 或腦腸軸假說是否成立。
- 釐清失眠預測是否只是不良反應關聯。
- 評估在腸躁症族群中，神經精神風險與效益是否可接受。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: cycloserine prescribing information, Dr. Reddys Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8e7e2665-7a3d-3f54-9f92-5fe845f02ef9) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

