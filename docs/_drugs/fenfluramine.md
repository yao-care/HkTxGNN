---
layout: default
title: Fenfluramine
parent: 僅模型預測 (L5)
nav_order: 368
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "FENFLURAMINE"
predicted_indications: ["proximal 16p11.2 microdeletion syndrome", "hypervitaminosis", "obsolete hypertelorism (disease)", "frontorhiny"]
description: "Fenfluramine：預測新適應症為16p11.2 近端微缺失症候群 (proximal 16p11.2 microdeletion syndrome)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Fenfluramine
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

## Fenfluramine: 16p11.2 近端微缺失症候群 (proximal 16p11.2 microdeletion syndrome)
{: .text-alpha }

## 一句話總結

Fenfluramine 是一種血清素釋放劑，原本用於肥胖症（含單基因肥胖）的治療。
TxGNN 模型預測它可能對**16p11.2 近端微缺失症候群 (proximal 16p11.2 microdeletion syndrome)** 有效，
但目前**沒有任何臨床試驗或文獻**支持，僅為模型預測，屬於假說階段。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 16p11.2 近端微缺失症候群 (proximal 16p11.2 microdeletion syndrome) |
| TxGNN 預測分數 | 0.9993 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Fenfluramine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Fenfluramine 在治療與 Dravet 症候群及 Lennox-Gastaut 症候群相關之癲癇發作時發揮其治療作用的確切機轉未明。Fenfluramine 及其代謝物 norfenfluramine 對血清素 5-HT2 受體具有致效劑活性。」英文原文："The precise mechanism by which fenfluramine exerts its therapeutic effects in the treatment of seizures associated with Dravet syndrome and Lennox-Gastaut syndrome is unknown. Fenfluramine and the metabolite, norfenfluramine, exhibit agonist activity at serotonin 5-HT2 receptors."（[DailyMed: Fintepla (fenfluramine) prescribing information, UCB, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e88f360e-33ad-4cd6-b2de-5ef885857c5d)，版本日期 2026-10-22；查閱日期 2026-11-19）。依藥理常識，fenfluramine 是血清素釋放劑，具有 5-HT2C／5-HT2A 促效作用，並可調節 sigma-1 受體。這些推論屬假說層級，並非來自本次彙整的臨床證據。

16p11.2 近端微缺失（涵蓋 SH2B1 基因）與肥胖有關，也常伴隨癲癇與自閉症譜系特徵。這與 fenfluramine 原本的抗肥胖用途，以及其在癲癇症候群（如 Dravet 與 Lennox-Gastaut 症候群）的應用有部分重疊，因此模型預測在機轉上有可能成立。

但必須強調：此關聯目前只有計算預測，沒有任何試驗或文獻佐證。此外，5-HT2B 促效作用相關的心臟瓣膜病變與肺高壓風險，是此藥物不容忽視的安全疑慮。

同一份預測清單中的其他候選（hypervitaminosis、obsolete hypertelorism、frontorhiny）皆未找到合理的機轉連結，其高分來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據，不建議推進。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68504 | FINTEPLA ORAL SOLUTION 2.2MG/ML | 單一成分 | UCB PHARMA (HONG KONG) LIMITED | 有效 |

<!-- licenses:end -->

製造商／持證商：UCB Pharma (Hong Kong) Limited。

<!-- review:begin hk-lf-20261225-fenfluramine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Fenfluramine 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | fenfluramine (as hydrochloride) | 1 |
| 註冊證持有商 | UCB PHARMA (HONG KONG) LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-fenfluramine-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自藥物與疾病的關聯資料，並非仿單文字）：高血壓、肺動脈高壓、物質濫用／依賴、第 1 型與第 2 型糖尿病、糖尿病酮酸中毒、青光眼。
- **藥物交互作用**：已查詢到 100 筆，以下為部分範例。
  - **嚴重 (Major)**：Fentanyl、Dextromethorphan、Tramadol、Alfentanil、Almotriptan
  - **中度 (Moderate)**：Abciximab、Abiraterone、Acalabrutinib、Acarbose、Codeine、Dihydrocodeine、Formoterol、Ketorolac、Ibuprofen、Salbutamol、Ethanol、Alogliptin、Pioglitazone 等
  - 嚴重交互作用多為鴉片類與血清素相關藥物，需留意血清素症候群與中樞神經抑制風險。
- 其他警語與正式禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 模型分數雖高（0.9993），但沒有任何臨床試驗或文獻支持，證據等級僅為 L5。
- 仿單警語與 MOA 資料缺失，且該藥有心臟瓣膜病變與肺高壓的已知風險，目前不宜推進。

**若要推進需要：**
- 取得香港衛生署仿單，補齊警語與禁忌症資料
- 補充完整的作用機轉（MOA）資料
- 系統性檢索 16p11.2 微缺失症候群與 fenfluramine 的臨床前研究、病例報告及試驗登記
- 若有初步證據，需設計含心臟超音波追蹤的安全性監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Fintepla (fenfluramine) prescribing information, UCB, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e88f360e-33ad-4cd6-b2de-5ef885857c5d) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

