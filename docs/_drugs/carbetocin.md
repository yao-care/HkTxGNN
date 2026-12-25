---
layout: default
title: Carbetocin
parent: 僅模型預測 (L5)
nav_order: 159
evidence_level: L5
indication_count: 2
monitor_inn: "CARBETOCIN"
predicted_indications: ["isotretinoin-like syndrome", "Goodman syndrome"]
last_modified_at: 2026-11-24
description: "Carbetocin：預測新適應症為類異維A酸症候群 (isotretinoin-like syndrome)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Carbetocin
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

## Carbetocin：長效催產素類似物 → 類異維A酸症候群 (isotretinoin-like syndrome)
{: .text-alpha }

## 一句話總結

Carbetocin 是長效催產素（oxytocin）類似物，作用於催產素受體。
TxGNN 模型預測它可能對**類異維A酸症候群 (isotretinoin-like syndrome)** 有效，但目前**沒有任何臨床試驗或文獻**支持這個方向，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 類異維A酸症候群 (isotretinoin-like syndrome) |
| TxGNN 預測分數 | 0.9915 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Carbetocin 作用機轉（非官方翻譯）：「催產素受體促效劑」。英文原文："Oxytocin receptor agonist"（[ChEMBL CHEMBL3301668 (carbetocin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3301668)，CC BY-SA 3.0；查閱日期 2026-11-19）。根據已知資訊，carbetocin 是長效催產素類似物，與催產素受體（OXTR）結合，臨床上用於預防子宮收縮乏力引起的產後出血。

類異維A酸症候群是一種類似視黃酸胚胎病變的發育性畸形疾病。就現有資料而言，催產素受體促效作用與此疾病的病程之間，並沒有明確的生物學關聯。

因此，這項預測目前只能視為模型產生的假說，不能視為有機轉支持的結論。在補充機轉與疾病病理的證據之前，不宜過度解讀 0.9915 的分數。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-50670 | DURATOCIN INJ 100MCG/ML | 單一成分 | FERRING PHARMACEUTICALS LTD | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-carbetocin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Carbetocin 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | carbetocin | 1 |
| 註冊證持有商 | FERRING PHARMACEUTICALS LTD | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-carbetocin-1 -->

## 安全性考量

**藥物交互作用**：藥理資料僅顯示 carbetocin 的作用標靶為催產素受體（OXTR），未記載具體的藥物間交互作用。

其餘安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測僅來自模型分數，沒有任何臨床試驗或文獻直接研究類異維A酸症候群，證據等級為 L5。
- 催產素受體促效作用與該疾病的病理之間缺乏可說明的機轉關聯。

**若要推進需要：**
- 補充 carbetocin 的完整作用機轉資料，並評估與該疾病病理的關聯
- 進行文獻與試驗檢索，確認是否有任何直接相關的研究
- 取得香港原廠仿單的警語與禁忌症，完成基本安全性篩選
- 確認該疾病是否有合理的給藥族群與給藥途徑

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL3301668 (carbetocin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3301668) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

