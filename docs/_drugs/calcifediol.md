---
layout: default
title: Calcifediol
parent: 僅模型預測 (L5)
nav_order: 145
evidence_level: L5
indication_count: 1
monitor_inn: "CALCIFEDIOL"
predicted_indications: ["renal tubular acidosis"]
last_modified_at: 2026-11-24
description: "Calcifediol：預測新適應症為Renal tubular acidosis（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Calcifediol
{: .fs-9 }

證據等級: **L5** | 預測適應症: **1** 個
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

## Calcifediol: Renal tubular acidosis
{: .text-alpha }

## 一句話總結

Calcifediol 是循環中的 25-羥基維生素 D，為活性型維生素 D（calcitriol）的直接前驅物。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Renal tubular acidosis |
| TxGNN 預測分數 | 0.9986 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Calcifediol 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Calcifediol（25-羥基維生素D 3）為維生素D 3活性形式calcitriol（1,25-二羥基維生素D 3）的前激素。Calcifediol主要於腎臟中經由細胞色素P450 27B1（CYP27B1）（亦稱為1-α羥化酶）轉化為calcitriol。」英文原文："Calcifediol (25-hydroxyvitamin D 3 ) is a prohormone of the active form of vitamin D 3, calcitriol (1,25‑dihydroxyvitamin D 3 ). Calcifediol is converted to calcitriol by cytochrome P450 27B1 (CYP27B1), also called 1-alpha hydroxylase, primarily in the kidney."（[DailyMed: Rayaldee (calcifediol) prescribing information, OPKO Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6a95effd-32a5-46b6-a30e-7f4f9bf8cc77)，版本日期 2024-01-19；查閱日期 2026-11-19）。從已知的生化角色來看，calcifediol 是肝臟代謝維生素 D 後的產物，也是臨床上評估維生素 D 狀態的標準生物標記，並可在腎臟進一步轉化為活性的 calcitriol。因此在維生素 D 缺乏的情境下使用，機轉上具有合理性。

需要注意的是，這個疾病名稱在本體論（ontology）中已被標記為「淘汰」，看起來是現行「維生素 D 缺乏症」條目的舊版重複項。因此 0.9999 的高分應視為模型輸出，不宜過度解讀。此外，這個用途與藥物本身性質高度接近，較像是近似原有用途，而非真正的再利用。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68725 | RAYALDEE EXTENDED-RELEASE SOFT CAPSULES 30MCG | 單一成分 | NICOYA THERAPEUTICS (HONG KONG) LIMITED | 有效 |
| HK-67894 | HIDROFEROL CAPSULES 0.266MG | 單一成分 | DCH AURIGA (HONG KONG) LIMITED - HEALTHCARE DIVISION | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-calcifediol-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Calcifediol 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | Calcifediol | 2 |
| 註冊證持有商 | NICOYA THERAPEUTICS (HONG KONG) LIMITED | 1 |
| 註冊證持有商 | DCH AURIGA (HONG KONG) LIMITED - HEALTHCARE DIVISION | 1 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-calcifediol-1 -->

## 安全性考量

- **藥物交互作用**：本次彙整的資料顯示共 57 筆交互作用，主要包括：
  - 重大（Major）：Cholecalciferol、Calcitriol、Burosumab
  - 中度（Moderate）：Fosphenytoin、Carbamazepine、Hydrochlorothiazide 與其他 thiazide 類利尿劑、巴比妥類（Amobarbital、Butalbital、Butabarbital）、Aluminum hydroxide、膽酸結合劑（Cholestyramine、Colesevelam、Colestipol）、Digitoxin、局部用 Calcipotriol 與 Calcitriol

其他警語與禁忌症資料不足，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測僅來自模型，沒有任何臨床試驗或文獻直接研究該疾病，證據等級為 L5。
- 預測的疾病名稱已屬淘汰條目，且用途接近藥物本身性質，再利用價值有限。

**若要推進需要：**
- 確認該疾病在現行本體論中對應的條目（現行的維生素 D 缺乏症），並重新評估預測
- 取得詳細的作用機轉資料
- 取得香港仿單中的核准適應症、警語與禁忌症
- 檢索並評估 calcifediol 用於維生素 D 缺乏症的既有臨床試驗與文獻

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Rayaldee (calcifediol) prescribing information, OPKO Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6a95effd-32a5-46b6-a30e-7f4f9bf8cc77) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

