---
layout: default
title: Levothyroxine Sodium
parent: 僅模型預測 (L5)
nav_order: 619
evidence_level: L5
indication_count: 4
drugbank_id: DB00451
monitor_inn: "Levothyroxine"
predicted_indications: ["renal hypodysplasia/aplasia", "bilateral renal agenesis", "Potter sequence", "Carney complex"]
last_modified_at: 2026-12-22
description: "Levothyroxine Sodium：預測新適應症為腎發育不全／無發育 (renal hypodysplasia/aplasia)（證據等級 L5）。香港藥劑製品註冊：15 張（有效 15 張）"
---

# Levothyroxine Sodium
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

## Levothyroxine Sodium: 腎發育不全／無發育 (renal hypodysplasia/aplasia)
{: .text-alpha }

## 一句話總結

Levothyroxine Sodium 是合成甲狀腺荷爾蒙製劑，在香港已有多張單一成分許可證。
TxGNN 模型預測它可能對**腎發育不全／無發育 (renal hypodysplasia/aplasia)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 腎發育不全／無發育 (renal hypodysplasia/aplasia) |
| TxGNN 預測分數 | 0.9967 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 15 張／共 15 張） |
| 許可證數 | 15 張（有效 15 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Levothyroxine Sodium 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「甲狀腺激素透過控制DNA轉錄及蛋白質合成發揮其生理作用。Triiodothyronine（T3）及L-thyroxine（T4）擴散進入細胞核，並與附著於DNA的甲狀腺受體蛋白結合。」英文原文："Thyroid hormones exert their physiologic actions through control of DNA transcription and protein synthesis. Triiodothyronine (T3) and L-thyroxine (T4) diffuse into the cell nucleus and bind to thyroid receptor proteins attached to DNA."（[DailyMed: Thyquidity (levothyroxine sodium) prescribing information, Oliva Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=028c0d6e-fb4c-4121-a8fb-340a2ef96371)，版本日期 2026-12-15；查閱日期 2026-12-22）。Levothyroxine 是合成的甲狀腺荷爾蒙，一般認為甲狀腺荷爾蒙參與胎兒期的整體發育，包括腎臟發育，這是這個預測唯一較為間接的生物學連結。

然而，腎發育不全／無發育是先天性結構畸形。出生後才給予 levothyroxine，預期無法逆轉已形成的結構異常。因此，這個機轉連結目前僅屬推測，缺乏任何實證支持。

此外，同一份資料中另有數個預測（如雙側腎無發育、Potter 序列）與本預測在疾病性質上高度相關，並非彼此獨立的證據。TxGNN 的高分反映的是模型內部的關聯程度，並不代表實際療效。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-56044 | LEVOTHYROXINE TAB 50MCG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-57829 | OROXINE TAB 50MCG | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |
| HK-57830 | OROXINE TAB 200MCG | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |
| HK-57831 | OROXINE TAB 100MCG | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |
| HK-58762 | LEVOTHYROXINE TAB 100MCG | 單一成分 | HIND WING CO LTD | 有效 |

上表列出其中 5 張（共 15 張）。

<!-- licenses:end -->

目前共有 15 張有效的單一成分許可證，此處僅列出其中 5 張。

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
本預測僅來自模型分數，沒有任何臨床試驗或文獻直接研究此疾病，證據等級為 L5。再者，腎發育不全／無發育屬先天結構畸形，出生後使用甲狀腺荷爾蒙在機轉上難以改變病程，故不建議推進。

**若要推進需要：**
- 取得作用機轉（MOA）資料，並釐清甲狀腺荷爾蒙與腎臟發育之間是否有可驗證的機轉連結
- 進行系統性文獻回顧，確認是否有任何直接研究此疾病的臨床或前臨床證據
- 取得香港仿單中的警語與禁忌資料，完成基本安全性評估
- 說明可能的用藥時機（例如產前或新生兒期）與劑型、給藥途徑是否可行

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Thyquidity (levothyroxine sodium) prescribing information, Oliva Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=028c0d6e-fb4c-4121-a8fb-340a2ef96371) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Thyquidity (levothyroxine sodium) prescribing information, Oliva Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=028c0d6e-fb4c-4121-a8fb-340a2ef96371) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

