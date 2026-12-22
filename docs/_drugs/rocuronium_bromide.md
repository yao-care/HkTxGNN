---
layout: default
title: Rocuronium Bromide
parent: 僅模型預測 (L5)
nav_order: 930
evidence_level: L5
indication_count: 9
drugbank_id: DB00728
monitor_inn: "Rocuronium"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "cauda equina syndrome", "atrophoderma vermiculata", "ulerythema ophryogenesis", "obsolete neurogenic bladder (disease)", "irritable bowel syndrome", "sciatic neuropathy", "headache disorder"]
last_modified_at: 2026-12-22
description: "Rocuronium Bromide：預測新適應症為偏頭痛 (migraine disorder)（證據等級 L5）。香港藥劑製品註冊：6 張（有效 6 張）"
---

# Rocuronium Bromide
{: .fs-9 }

證據等級: **L5** | 預測適應症: **9** 個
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

## Rocuronium Bromide: 偏頭痛 (migraine disorder)
{: .text-alpha }

## 一句話總結

Rocuronium Bromide 是一種非去極化神經肌肉阻斷劑，在香港已有多張單一成分注射劑許可證。
TxGNN 模型預測它可能對**偏頭痛 (migraine disorder)** 有效，但目前沒有任何研究直接支持這個方向，僅有 **1 個**一般性的兒童藥物動力學試驗（與偏頭痛無直接關聯）。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 偏頭痛 (migraine disorder) |
| TxGNN 預測分數 | 0.9990 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 6 張／共 6 張） |
| 許可證數 | 6 張（有效 6 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Rocuronium Bromide 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Rocuronium bromide為一種非去極化神經肌肉阻斷劑，起效時間視乎劑量而定，屬快速至中等，作用持續時間為中等。其透過在運動終板競爭膽鹼能受體而發揮作用。此作用可被乙醯膽鹼酯酶抑制劑（例如neostigmine及edrophonium）拮抗。」英文原文："Rocuronium bromide is a nondepolarizing neuromuscular blocking agent with a rapid to intermediate onset depending on dose and intermediate duration. It acts by competing for cholinergic receptors at the motor end-plate. This action is antagonized by acetylcholinesterase inhibitors, such as neostigmine and edrophonium."（[DailyMed: rocuronium bromide prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=309aeb1b-8022-4df7-8194-ae6529e3395c)，版本日期 2026-12-04；查閱日期 2026-12-22）。就已知藥理而言，Rocuronium 是競爭性的菸鹼型乙醯膽鹼受體拮抗劑，作用於神經肌肉接合處，使骨骼肌鬆弛。

偏頭痛的病理生理涉及 CGRP、三叉神經血管系統活化與皮質擴散抑制等機制，與神經肌肉接合處的阻斷作用並無已知的關聯。因此，0.9990 的高分較可能是模型運算的結果，並未獲得機轉或臨床資料支持。

整體而言，這項預測目前只能視為計算層面的假說，不宜作為進一步開發的依據。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT01431326](https://clinicaltrials.gov/study/NCT01431326) | N/A | 完成 | 3520 | 兒童在常規照護下使用未充分研究藥物的藥物動力學研究；並未測試 Rocuronium 對偏頭痛的療效 |

## 文獻證據

目前無相關文獻。

## 香港上市資訊

本藥在香港目前有效的單一成分注射劑許可證如下，劑型與核准適應症欄位在本報告所用資料中未有記載。

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-59706 | ROCURONIUM SOLUTION FOR INJ 10MG/ML | 單一成分 | MEKIM LTD | 有效 |
| HK-64818 | ROCURONIUM KABI SOLUTION FOR INJECTION/INFUSION 50MG/5ML | 單一成分 | FRESENIUS KABI HONG KONG LIMITED | 有效 |
| HK-67000 | ROCURONIUM B. BRAUN SOLUTION FOR INJECTION/INFUSION 50MG/5ML | 單一成分 | B. BRAUN MEDICAL (HK) LTD | 有效 |
| HK-67201 | ROCURONIUM BROMIDE SOLUTION FOR INJECTION/INFUSION 50MG/5ML | 單一成分 | MAIN LIFE CORP LTD | 有效 |
| HK-67219 | ROCURONIUM BROMIDE KALCEKS SOLUTION FOR INJECTION/INFUSION 50MG/5ML | 單一成分 | SB PHARMA LIMITED | 有效 |

上表列出其中 5 張（共 6 張）。

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗或文獻直接研究 Rocuronium 對偏頭痛的作用，唯一登記的試驗是與偏頭痛無關的一般性藥物動力學研究，因此證據等級僅為 L5。
- 神經肌肉阻斷作用與偏頭痛的病理機轉之間缺乏合理的連結，且 Rocuronium 僅限於監測環境下以注射方式使用，不適合作為偏頭痛的治療選項。

**若要推進需要：**
- 取得明確的作用機轉資料，並提出偏頭痛相關的機轉假說
- 有直接以偏頭痛為對象的前臨床或臨床研究證據
- 取得香港原廠仿單的警語與禁忌資料，完成安全性評估

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: rocuronium bromide prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=309aeb1b-8022-4df7-8194-ae6529e3395c) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

