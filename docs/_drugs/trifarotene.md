---
layout: default
title: Trifarotene
parent: 僅模型預測 (L5)
nav_order: 907
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Trifarotene：預測新適應症為血漿鋅偏高 (zinc, elevated plasma)（證據等級 L5）。原適應症：痤瘡 (acne)"
monitor_inn: "Trifarotene"
predicted_indications: ["zinc, elevated plasma", "pyogenic arthritis-pyoderma gangrenosum-acne syndrome"]
---

# Trifarotene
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

## Trifarotene：從痤瘡到血漿鋅偏高
{: .text-alpha }

## 一句話總結

Trifarotene 是一種外用維生素 A 酸類（retinoid）藥物，原本用於治療痤瘡（acne）。
TxGNN 模型預測它可能對**血漿鋅偏高 (zinc, elevated plasma)** 有效，但目前**沒有任何臨床試驗與文獻**支持這個方向，僅屬於模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 痤瘡 (acne) |
| 預測新適應症 | 血漿鋅偏高 (zinc, elevated plasma) |
| TxGNN 預測分數 | 0.9940 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Trifarotene 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Trifarotene 為視網酸受體（RAR）之致效劑，對 RAR 之 gamma 亞型具特別活性。刺激 RAR 會調節與多種過程相關之標的基因，包括細胞分化及發炎之媒介。」英文原文："Trifarotene is an agonist of retinoic acid receptors (RAR), with particular activity at the gamma subtype of RAR. Stimulation of RAR results in modulation of target genes which are associated with various processes, including cell differentiation and mediation of inflammation."（[DailyMed: Aklief (trifarotene) prescribing information, Galderma Laboratories, L.P.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=62d910db-85a6-4696-b69b-4bd2f3080cfc)，版本日期 2024-09-16；查閱日期 2026-11-19）。從藥理資料可知，Trifarotene 是一種視網酸受體（RAR）的配體，作用於 RAR-α、RAR-β 與 RAR-γ，其中以 RAR-γ 選擇性最受關注，主要影響表皮角質細胞的分化。它的代謝高度不穩定，外用時全身暴露量有限。

血漿鋅偏高是一種全身性的代謝或實驗室指標異常，與 RAR-γ 路徑沒有已知關聯。因此，**本報告未發現合理的機轉連結**。TxGNN 模型（深度學習）給出的高分（0.9940）可能反映模型從相關疾病之間學到的相似性，而非生物學證據，缺乏臨床或文獻佐證，應視為假設而非結論。

其他排名較前的預測也多缺乏支持。例如「PAPA 症候群（化膿性關節炎－壞疽性膿皮症－痤瘡症候群）」只有痤瘡部分在理論上可能受益，但無法處理全身性自體發炎問題；「皮脂腺蠕形蟎感染」的 Trifarotene 沒有抗寄生蟲活性。這些同樣都停留在 L5 層級。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-67256 | AKLIEF CREAM 50 MICROGRAM/G | 單一成分 | GALDERMA HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

廠商為 GALDERMA HONG KONG LIMITED，屬單一成分製劑，許可證狀態見上表。

<!-- review:begin hk-lic-20261201s-trifarotene-1 -->

> **查核更正（2026-12-01）**：原文為「屬單一成分製劑，許可證狀態為有效。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-trifarotene-1 -->

---

<!-- review:begin hk-lf-20261225-trifarotene-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Trifarotene 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | Trifarotene | 1 |
| 註冊證持有商 | GALDERMA HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-trifarotene-1 -->

## 安全性考量

- **藥物交互作用**：資料庫中僅有 3 筆藥理標靶關聯（RAR-α、RAR-β、RAR-γ），並非具臨床意義的藥物間交互作用，未提供嚴重度分級。
- **全身暴露**：資料顯示 Trifarotene 代謝不穩定，外用時全身暴露有限。

其他警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 10 個預測適應症全數停留在 L5（僅有模型預測），沒有臨床試驗或文獻。首位預測（血漿鋅偏高）在機轉上也找不到合理連結。
- 外用劑型且全身暴露低，對全身性疾病的相關性更低。

**若要推進需要：**
- 補齊作用機轉資料，確認 RAR 路徑與鋅代謝是否有任何關聯
- 取得香港仿單的警語與禁忌症資料
- 若仍想探索，優先考慮與皮膚、毛囊相關的預測（例如 PAPA 症候群的痤瘡表現），並先做文獻回顧與前臨床驗證
- 確認血漿鋅偏高是否有以外用藥物處理的臨床需求，否則不建議投入資源

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Aklief (trifarotene) prescribing information, Galderma Laboratories, L.P.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=62d910db-85a6-4696-b69b-4bd2f3080cfc) |
| 2026-12-01 | 「屬單一成分製劑，許可證狀態為有效。…」→「屬單一成分製劑，許可證狀態見上表。…」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

