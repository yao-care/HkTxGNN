---
layout: default
title: Carbenoxolone
parent: 僅模型預測 (L5)
nav_order: 158
drugbank_id: DB02329
evidence_level: L5
indication_count: 7
monitor_inn: "Carbenoxolone"
predicted_indications: ["non-syndromic esophageal malformation", "vitamin deficiency disorder", "biotin metabolic disease", "filariasis", "bile duct disease", "bile duct neoplasm", "tinea nigra"]
last_modified_at: 2026-11-24
description: "Carbenoxolone：預測新適應症為非症候群性食道畸形 (non-syndromic esophageal malformation)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Carbenoxolone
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

## Carbenoxolone：作用機轉資料缺乏 → 非症候群性食道畸形 (non-syndromic esophageal malformation)
{: .text-alpha }

## 一句話總結

Carbenoxolone 是一種已在香港取得許可證的單一成分藥物。
TxGNN 模型預測它可能對**非症候群性食道畸形 (non-syndromic esophageal malformation)** 有效，
但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 非症候群性食道畸形 (non-syndromic esophageal malformation) |
| TxGNN 預測分數 | 1.0000 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Carbenoxolone 作用機轉（非官方翻譯）：「11-β-羥基類固醇去氫酶抑制劑」。英文原文："11-beta-hydroxysteroid dehydrogenase inhibitor"（[ChEMBL CHEMBL499915 (carbenoxolone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL499915)，CC BY-SA 3.0；查閱日期 2026-11-19）。

食道畸形（例如食道閉鎖、氣管食道瘻管）屬於先天發育與外科處理的問題。Carbenoxolone 一般被認為具黏膜保護與阻斷間隙連接的特性，對結構性畸形缺乏合理的治療角色。模型可能是從後天性食道黏膜疾病轉移了訊號，這點需要謹慎看待。

總體而言，這個預測目前僅有很高的模型分數支持，生物學上的合理性不足。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-25547 | HERPESAN GEL 2% | 單一成分 | JACOBSON MEDICAL (HONG KONG) LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-carbenoxolone-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Carbenoxolone 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | carbenoxolone sodium | 1 |
| 註冊證持有商 | JACOBSON MEDICAL (HONG KONG) LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-carbenoxolone-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 證據等級為 L5，沒有任何直接研究此疾病的臨床試驗或文獻。
- 先天性食道畸形屬發育與外科問題，與藥物的已知作用缺乏合理的生物學連結，且作用機轉資料缺失。

**若要推進需要：**
- 補齊 Carbenoxolone 的作用機轉資料
- 取得香港衛生署仿單中的警語與禁忌資訊
- 提出具體的生物學假說，並以前臨床研究驗證其與食道畸形的關聯
- 確認給藥途徑與目標疾病的相容性（目前許可證為凝膠製劑）

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL499915 (carbenoxolone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL499915) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

