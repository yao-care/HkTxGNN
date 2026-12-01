---
layout: default
title: Calcitriol
parent: 僅模型預測 (L5)
nav_order: 147
evidence_level: L5
indication_count: 5
monitor_inn: "CALCITRIOL"
predicted_indications: ["obsolete vitamin D deficiency", "renal tubular acidosis", "acromesomelic dysplasia, Campailla Martinelli type", "craniofacial conodysplasia", "hereditary hypophosphatemic rickets"]
last_modified_at: 2026-11-24
description: "Calcitriol：預測新適應症為已淘汰的維生素 D 缺乏症 (obsolete vitamin D deficiency)（證據等級 L5）。香港藥劑製品註冊：8 張（有效 8 張）"
---

# Calcitriol
{: .fs-9 }

證據等級: **L5** | 預測適應症: **5** 個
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

## Calcitriol：活性維生素 D 類似物 → 已淘汰的維生素 D 缺乏症 (obsolete vitamin D deficiency)
{: .text-alpha }

## 一句話總結

Calcitriol 是活性型維生素 D（1,25-二羥維生素 D3），用於調節鈣磷代謝。
TxGNN 模型預測它可能對**已淘汰的維生素 D 缺乏症 (obsolete vitamin D deficiency)** 有效，但目前**沒有任何臨床試驗或文獻**支持這個預測，僅屬模型推論。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 已淘汰的維生素 D 缺乏症 (obsolete vitamin D deficiency) |
| TxGNN 預測分數 | 0.9996 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 8 張／共 8 張） |
| 許可證數 | 8 張（有效 8 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Calcitriol 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Calcitriol 的內源性合成與分解代謝，以及影響這些過程的生理調控機制，在調節血清 calcitriol 濃度方面扮演關鍵角色。生理上的每日生成量通常為 0.5 至 1.0 mcg，在骨質合成增加期間（例如生長期或懷孕期）會略高。」英文原文："Endogenous synthesis and catabolism of calcitriol, as well as physiological control mechanisms affecting these processes, play a critical role regulating the serum level of calcitriol. Physiological daily production is normally 0.5 to 1.0 mcg and is somewhat higher during periods of increased bone synthesis (eg, growth or pregnancy)."（[DailyMed: calcitriol prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=45f78bbe-4bbc-404d-a061-ead3db50908e)，版本日期 2026-10-15；查閱日期 2026-11-19）。Calcitriol 是維生素 D 的活性形式，因此與維生素 D 缺乏在生物學上有明顯關聯，這也是模型給出高分的可能原因。

但此預測有兩個問題。第一，該疾病術語在本體論中已被標記為「已淘汰」，預測很可能只是舊術語造成的結果。第二，營養性維生素 D 缺乏通常以 cholecalciferol 或 ergocalciferol 補充，並非以 calcitriol 為首選。

整體而言，這個預測缺乏臨床證據支持，不宜視為有效的再利用方向。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-65345 | OSTOVEL CAPSULES 0.25MCG | 單一成分 | HEALTHCARE PHARMASCIENCE LIMITED | 有效 |
| HK-57635 | CALCITRIOL-DP 0.25MCG CAP | 單一成分 | UNITED ITALIAN CORP (HK) LTD | 有效 |
| HK-52239 | OSTEODIOL CAP 0.25MCG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-52238 | OSTEODIOL CAP 0.5MCG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-05357 | ROCALTROL CAP 0.25UG | 單一成分 | PRUDENTLINK LIMITED | 有效 |

上表列出其中 5 張（共 8 張）。

<!-- licenses:end -->

## 安全性考量

- **藥物交互作用**：已查得 100 筆交互作用紀錄，主要包括：
  - 重大等級：Cholecalciferol、Calcifediol、Burosumab（其他維生素 D 類製劑或磷調節藥物，合併使用有高血鈣、高血磷等風險）
  - 中度等級：Hydrochlorothiazide 等噻嗪類利尿劑、Digoxin、Carbamazepine、Fosphenytoin、巴比妥類、含鋁抗酸劑、膽酸結合劑（Cholestyramine、Colestipol、Colesevelam）

其餘警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測雖分數很高（0.9996），但沒有任何臨床試驗或文獻，證據等級僅為 L5。
- 疾病術語已被淘汰，且營養性缺乏本就有更常用的維生素 D 製劑，因此不建議投入資源。

**若要推進需要：**
- 確認此疾病術語在現行分類中對應的疾病，並明確定義目標族群
- 取得 calcitriol 與 cholecalciferol 等標準療法的比較資料
- 取得作用機轉資料與香港仿單的警語及禁忌資訊
- 在有任何臨床或文獻證據之前，維持觀察

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: calcitriol prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=45f78bbe-4bbc-404d-a061-ead3db50908e) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

