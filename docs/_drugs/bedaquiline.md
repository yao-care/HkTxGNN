---
layout: default
title: Bedaquiline
parent: 僅模型預測 (L5)
nav_order: 98
evidence_level: L5
indication_count: 4
monitor_inn: "Bedaquiline"
predicted_indications: ["vulvovaginal candidiasis", "fascioliasis", "urea cycle disorder", "esophageal candidiasis"]
last_modified_at: 2026-11-24
description: "Bedaquiline：預測新適應症為外陰陰道念珠菌症 (vulvovaginal candidiasis)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Bedaquiline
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

## Bedaquiline：抗分枝桿菌 ATP 合成酶抑制劑 → 外陰陰道念珠菌症 (vulvovaginal candidiasis)
{: .text-alpha }

## 一句話總結

Bedaquiline 是一種抗結核藥物。TxGNN 模型預測它可能對**外陰陰道念珠菌症 (vulvovaginal candidiasis)** 有效，但目前**沒有任何臨床試驗或文獻**支持這個方向，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 外陰陰道念珠菌症 (vulvovaginal candidiasis) |
| TxGNN 預測分數 | 0.9988 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Bedaquiline 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Bedaquiline是一種二芳基喹啉類抗分枝桿菌藥物。[…] SIRTURO是一種二芳基喹啉類抗分枝桿菌藥物，藉由與該酵素的c次單元結合而抑制分枝桿菌ATP（腺苷5'-三磷酸）合成酶，此酵素為M. tuberculosis產生能量所必需。」英文原文："Bedaquiline is a diarylquinoline antimycobacterial drug. […] SIRTURO is a diarylquinoline antimycobacterial drug that inhibits mycobacterial ATP (adenosine 5'- triphosphate) synthase, by binding to subunit c of the enzyme that is essential for the generation of energy in M. tuberculosis."（[DailyMed: Sirturo (bedaquiline fumarate) prescribing information, Janssen Products, LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1534c9ae-4948-4cf4-9f66-222a99db6d0e)，版本日期 2025-10-17；查閱日期 2026-11-19）。就已知的藥理資訊，Bedaquiline 作用於分枝桿菌的 ATP 合成酶，這個標靶在念珠菌屬中並沒有已確立的對應角色。

因此，從機轉上看不出明顯的關聯。這個高分較可能是模型網路結構造成的假象，而非真實的藥理訊號。要把它視為值得推進的假說，仍需要體外抗黴菌活性等基礎資料的支持。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-64766 | SIRTURO TABLETS 100MG | 單一成分 | JOHNSON & JOHNSON (HONG KONG) LTD. | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-bedaquiline-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Bedaquiline 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | bedaquiline (as fumarate) | 1 |
| 註冊證持有商 | JOHNSON & JOHNSON (HONG KONG) LTD. | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-bedaquiline-1 -->

## 安全性考量

**藥物交互作用**：已查詢到 100 筆交互作用紀錄，以下列出部分主要項目：
- **嚴重 (Major)**：Dexamethasone、Clarithromycin、Picosulfuric acid、Polyethylene glycol (3350 含電解質)、Dolasetron、Palonosetron、Sodium sulfate
- **中度 (Moderate)**：Acarbose、Famotidine、Doxycycline、Pioglitazone、Loperamide、Bupropion、Bisacodyl、Minocycline、Tetracycline、Naltrexone 等

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測沒有任何臨床試驗或文獻支持，機轉上也缺乏合理的關聯，證據等級為 L5。高分很可能是模型的假象。

**若要推進需要：**
- 取得 Bedaquiline 對念珠菌屬的體外抗黴菌活性資料
- 補齊作用機轉資料，並釐清與念珠菌感染的可能關聯
- 取得原廠仿單的警語與禁忌症，進行安全性評估
- 評估給藥途徑是否適合外陰陰道感染（目前尚未評估）

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Sirturo (bedaquiline fumarate) prescribing information, Janssen Products, LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1534c9ae-4948-4cf4-9f66-222a99db6d0e) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

