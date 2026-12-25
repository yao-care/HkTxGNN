---
layout: default
title: Adenosine
parent: 僅模型預測 (L5)
nav_order: 27
evidence_level: L5
indication_count: 1
monitor_inn: "ADENOSINE"
predicted_indications: ["obsolete bundle branch block"]
last_modified_at: 2026-11-24
description: "Adenosine：預測新適應症為已廢棄的束支傳導阻滯 (obsolete bundle branch block)（證據等級 L5）。香港藥劑製品註冊：3 張（有效 3 張）"
---

# Adenosine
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

## Adenosine：腺苷受體促效劑 → 已廢棄的束支傳導阻滯 (obsolete bundle branch block)
{: .text-alpha }

## 一句話總結

Adenosine 是腺苷類藥物，目前在香港有注射劑型上市。
TxGNN 模型預測它可能對**已廢棄的束支傳導阻滯 (obsolete bundle branch block)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 已廢棄的束支傳導阻滯 (obsolete bundle branch block) |
| TxGNN 預測分數 | 0.9994 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Adenosine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Adenosine Injection 可減慢經房室（A-V）結的傳導時間，可中斷經房室結的折返路徑，並可使陣發性上心室頻脈（PSVT）病人恢復正常竇性節律，包括與 Wolff-Parkinson-White 症候群相關的 PSVT。Adenosine Injection 會被 methylxanthine 類（如 caffeine 及 theophylline）競爭性拮抗，並會被核苷轉運阻斷劑（如 dipyridamole）增強其作用。」英文原文："Adenosine Injection slows conduction time through the A-V node, can interrupt the reentry pathways through the A-V node, and can restore normal sinus rhythm in patients with paroxysmal supraventricular tachycardia (PSVT), including PSVT associated with Wolff-Parkinson-White Syndrome. Adenosine Injection is antagonized competitively by methylxanthines such as caffeine and theophylline, and potentiated by blockers of nucleoside transport such as dipyridamole."（[DailyMed: adenosine prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9508caf5-0e3a-4d32-909d-bff7ea40ec30)，版本日期 2026-08-31；查閱日期 2026-11-19）。就一般藥理知識而言，Adenosine 作用於房室結的 A1 受體，可減緩傳導，因此與心臟傳導相關疾病在機轉上有一定關聯。

然而，束支傳導阻滯屬於房室結以下（結下）的傳導缺陷，減緩傳導並不是這類疾病的治療效果。此外，「束支傳導阻滯」這個詞在疾病本體分類中已被標示為廢棄（obsolete），因此這個高分預測可能只是來自已淘汰的疾病節點，而非真正的藥物再利用訊號。

整體而言，0.9994 的預測分數很高，但沒有任何臨床證據佐證，解讀時必須非常保守。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-43112 | ADENOSCAN INJ 3MG/ML | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |
| HK-18525 | HEPATOSWISS FOR IV INFUSION INJ | 複方 | WILCOME PHARMACEUTICAL CO LTD | 有效 |
| HK-18057 | HEPATOSWISS IM INJ | 複方 | WILCOME PHARMACEUTICAL CO LTD | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-adenosine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Adenosine 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | adenosine | 1 |
| 有效成分組合（註冊名單原文） | adenosine; choline orotate; cyanocobalamin; hydroxocobalamin | 1 |
| 有效成分組合（註冊名單原文） | adenosine; choline orotate; cyanocobalamin; hydroxocobalamin; lignocaine hydrochloride | 1 |
| 註冊證持有商 | WILCOME PHARMACEUTICAL CO LTD | 2 |
| 註冊證持有商 | SANOFI HONG KONG LIMITED | 1 |
| 製劑類別 | 複方 | 2 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-adenosine-1 -->

## 安全性考量

- **藥物交互作用**（共查得 100 筆，以下列出主要者）：
  - 嚴重（Major）：Cisapride、Dolasetron、Papaverine
  - 中度（Moderate）：Famotidine、Clarithromycin、Granisetron、Levofloxacin、Ondansetron、Palonosetron

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測僅來自模型，沒有臨床試驗或文獻佐證，證據等級為 L5。
- 目標疾病為已廢棄的疾病名稱，且束支傳導阻滯屬結下缺陷，腺苷減緩傳導的作用在機轉上並不合理，預測可能是分類節點造成的假象。

**若要推進需要：**
- 確認該廢棄疾病節點對應的現行疾病名稱，重新評估預測是否仍有意義
- 補充 Adenosine 的作用機轉資料
- 取得香港原廠仿單的警語與禁忌症資料
- 在有明確臨床或機轉證據前，不建議投入進一步開發

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: adenosine prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9508caf5-0e3a-4d32-909d-bff7ea40ec30) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

