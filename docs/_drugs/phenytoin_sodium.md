---
layout: default
title: Phenytoin Sodium
parent: 僅模型預測 (L5)
nav_order: 827
evidence_level: L5
indication_count: 3
drugbank_id: DB00252
monitor_inn: "Phenytoin"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia", "beta-ketothiolase deficiency"]
last_modified_at: 2026-12-22
description: "Phenytoin Sodium：預測新適應症為三叉神經腫瘤 (trigeminal nerve neoplasm)（證據等級 L5）。香港藥劑製品註冊：5 張（有效 5 張）"
---

# Phenytoin Sodium
{: .fs-9 }

證據等級: **L5** | 預測適應症: **3** 個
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

## Phenytoin Sodium: 三叉神經腫瘤 (trigeminal nerve neoplasm)
{: .text-alpha }

## 一句話總結

Phenytoin Sodium 是一種抗癲癇藥物，在香港有多張有效許可證。
TxGNN 模型預測它可能對**三叉神經腫瘤 (trigeminal nerve neoplasm)** 有效，
但目前**沒有臨床試驗**，且文獻中沒有直接研究此疾病的證據，因此僅屬模型預測階段。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 三叉神經腫瘤 (trigeminal nerve neoplasm) |
| TxGNN 預測分數 | 0.9999 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 5 張／共 5 張） |
| 許可證數 | 5 張（有效 5 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Phenytoin Sodium 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Phenytoin 發揮其治療效果的確切機轉尚未確立，但一般認為涉及對細胞膜鈉離子通道的電位依賴性阻斷，從而減少持續性高頻神經元放電。」英文原文："The precise mechanism by which phenytoin exerts its therapeutic effect has not been established but is thought to involve the voltage-dependent blockade of membrane sodium channels resulting in a reduction in sustained high-frequency neuronal discharges."（[DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, Coupler LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=618272bb-eda8-8f65-e063-6394a90a9beb)，版本日期 2026-11-30；查閱日期 2026-12-22）。根據已知資訊，Phenytoin 是經典的抗癲癇藥物，已在神經系統疾病的臨床使用中累積長期經驗，機轉上是否適用於三叉神經腫瘤，仍需進一步驗證。

與此預測相關的文獻，主要討論的是三叉神經痛（trigeminal neuralgia）的治療，以及 Sturge-Weber 症候群的病例經驗，並未直接研究三叉神經腫瘤。這些資料只能說明 Phenytoin 在三叉神經相關疼痛上有使用經驗，不能視為對三叉神經腫瘤療效的支持。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

下列兩篇文獻與此預測的疾病只有間接關聯，並未直接研究三叉神經腫瘤：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [17997704](https://pubmed.ncbi.nlm.nih.gov/17997704/) | 2007 | Review | Expert Rev Neurother | 回顧三叉神經痛的內外科治療選項，主題為神經痛而非腫瘤 |
| [9157801](https://pubmed.ncbi.nlm.nih.gov/9157801/) | 1997 | 病例系列 | An Esp Pediatr | 回顧 14 例 Sturge-Weber 症候群的臨床特徵與治療反應，與腫瘤無直接關聯 |

## 香港上市資訊

香港有 5 張有效的單一成分許可證，涵蓋注射劑、膠囊與口服懸液：

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-07909 | DILANTIN CAP 100MG | 單一成分 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |
| HK-07913 | DILANTIN SUSP 125MG/5ML | 單一成分 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |
| HK-19932 | DILANTIN INJ 250MG/5ML | 單一成分 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |
| HK-47301 | PHENYTOIN INJ 250MG/5ML | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-65291 | DILANTIN EXTENDED CAPSULES 30MG | 單一成分 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
目前只有模型預測，沒有任何臨床試驗，文獻也未直接研究三叉神經腫瘤。現有資料多與三叉神經痛相關，不足以支持推進此適應症。

**若要推進需要：**
- 取得香港原廠仿單的警語與禁忌症資料
- 補充詳細的作用機轉資料，分析與腫瘤的機轉關聯
- 搜尋並評估直接針對三叉神經腫瘤的臨床或前臨床研究
- 評估 Phenytoin 在此族群的風險效益，並確認是否有合理的臨床試驗設計

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, Coupler LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=618272bb-eda8-8f65-e063-6394a90a9beb) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, Coupler LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=618272bb-eda8-8f65-e063-6394a90a9beb) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

