---
layout: default
title: Phentermine Hydrochloride
parent: 僅模型預測 (L5)
nav_order: 820
evidence_level: L5
indication_count: 4
drugbank_id: DB00191
monitor_inn: "Phentermine"
predicted_indications: ["hypervitaminosis", "proximal 16p11.2 microdeletion syndrome", "obsolete hypertelorism (disease)", "frontorhiny"]
last_modified_at: 2026-12-22
description: "Phentermine Hydrochloride：預測新適應症為高維生素症 (hypervitaminosis)（證據等級 L5）。香港藥劑製品註冊：11 張（有效 11 張）"
---

# Phentermine Hydrochloride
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

## Phentermine Hydrochloride: 高維生素症 (hypervitaminosis)
{: .text-alpha }

## 一句話總結

Phentermine Hydrochloride 是一種擬交感神經胺類的食慾抑制劑。
TxGNN 模型預測它可能對**高維生素症 (hypervitaminosis)** 有效，但目前**沒有任何臨床試驗或文獻**支持這個方向，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 高維生素症 (hypervitaminosis) |
| TxGNN 預測分數 | 0.9957 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 11 張／共 11 張） |
| 許可證數 | 11 張（有效 11 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Phentermine Hydrochloride 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Phentermine 是一種擬交感神經胺，其藥理活性與此類用於肥胖症的原型藥物 amphetamine（d- 及 dll-amphetamine）相似。此類用於肥胖症的藥物通常稱為「食慾抑制劑」（anorectics 或 anorexigenics）。目前尚未確立此類藥物治療肥胖症的主要作用為抑制食慾，因為亦可能涉及其他中樞神經系統作用或代謝效應。」英文原文："Phentermine is a sympathomimetic amine with pharmacologic activity similar to the prototype drugs of this class used in obesity, amphetamine (d- and dll-amphetamine). Drugs of this class used in obesity are commonly known as “anorectics” or “anorexigenics.” It has not been established that the primary action of such drugs in treating obesity is one of appetite suppression since other central nervous system actions, or metabolic effects, may also be involved."（[DailyMed: Lomaira (phentermine hydrochloride) prescribing information, Calvin Scott & Co., Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0718f0f3-77f2-45d7-be12-1ed718c8b806)，版本日期 2026-05-21；查閱日期 2026-12-22）。就一般藥理知識而言，phentermine 是擬交感神經胺，主要透過促進下視丘釋放正腎上腺素（對多巴胺與血清素的作用較弱）來抑制食慾。

高維生素症是維生素攝取過量造成的中毒狀態，處置原則是停止補充並給予支持性照護。中樞作用的食慾抑制劑在此情境下沒有可信的治療角色，我們未找到合理的機轉關聯。

0.9957 的高分只是模型輸出，較可能反映模型內部的關聯模式，而非生物學上的治療依據。因此這個預測不應被解讀為有療效的證據。

## 臨床試驗證據

目前無相關臨床試驗登記

## 文獻證據

目前無相關文獻

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-19829 | DUROMINE CAP 15MG | 單一成分 | INOVA PHARMACEUTICALS (HONG KONG) LIMITED | 有效 |
| HK-19830 | DUROMINE CAP 30MG | 單一成分 | INOVA PHARMACEUTICALS (HONG KONG) LIMITED | 有效 |
| HK-28878 | DUROMINE CAP 40MG CONTROLLED RELEASE | 單一成分 | INOVA PHARMACEUTICALS (HONG KONG) LIMITED | 有效 |
| HK-31640 | PANBESY CAP 15MG RETARD PELLETS | 單一成分 | DCH AURIGA (HONG KONG) LIMITED - HEALTHCARE DIVISION | 有效 |
| HK-33022 | REDUSA CAP 15MG | 單一成分 | JEAN-MARIE PHARMACAL CO LTD | 有效 |

上表列出其中 5 張（共 11 張）。

<!-- licenses:end -->

目前共有 11 張單一成分許可證，全部有效，此處僅列出前 5 張。

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗或文獻直接研究此疾病，證據等級為 L5，且機轉上找不到合理的治療關聯。
- 高維生素症的處置是停用維生素與支持性照護，食慾抑制劑沒有明確的作用位置。

**若要推進需要：**
- 補齊作用機轉資料，重新評估機轉關聯
- 取得香港衛生署仿單的警語與禁忌資料，完成安全性篩選
- 先以文獻回顧確認是否存在任何生物學或臨床依據，再考慮是否值得研究

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Lomaira (phentermine hydrochloride) prescribing information, Calvin Scott & Co., Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0718f0f3-77f2-45d7-be12-1ed718c8b806) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Lomaira (phentermine hydrochloride) prescribing information, Calvin Scott & Co., Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0718f0f3-77f2-45d7-be12-1ed718c8b806) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

