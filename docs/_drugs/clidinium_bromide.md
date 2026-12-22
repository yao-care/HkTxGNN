---
layout: default
title: Clidinium Bromide
parent: 僅模型預測 (L5)
nav_order: 242
evidence_level: L5
indication_count: 9
drugbank_id: DB00771
monitor_inn: "Clidinium"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "gastroduodenitis", "myasthenia gravis with thymus hyperplasia", "myasthenia, limb-girdle, autoimmune", "neonatal myasthenia gravis", "autoimmune disease of peripheral nervous system", "disease of receptor activity", "large intestine disease"]
last_modified_at: 2026-12-22
description: "Clidinium Bromide：預測新適應症為馬尾症候群 (cauda equina syndrome)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Clidinium Bromide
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

## Clidinium Bromide: 馬尾症候群 (cauda equina syndrome)
{: .text-alpha }

## 一句話總結

Clidinium Bromide 是一種四級銨類抗蕈毒鹼藥物，在香港以複方製劑形式登記。
TxGNN 模型預測它可能對**馬尾症候群 (cauda equina syndrome)** 有效，
但目前**沒有任何臨床試驗或文獻**直接支持此預測，僅屬模型推論。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 馬尾症候群 (cauda equina syndrome) |
| TxGNN 預測分數 | 0.9993 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Clidinium Bromide 作用機轉（非官方翻譯）：「蕈毒鹼型乙醯膽鹼受體 M3 拮抗劑；蕈毒鹼型乙醯膽鹼受體 M1 拮抗劑」。英文原文："Muscarinic acetylcholine receptor M3 antagonist; Muscarinic acetylcholine receptor M1 antagonist"（[ChEMBL CHEMBL1200950 (clidinium bromide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200950)，CC BY-SA 3.0；查閱日期 2026-12-22）。根據已知資訊，Clidinium 屬於四級銨類抗蕈毒鹼藥物，全身吸收有限，其在膀胱的藥理作用尚未被充分研究。

理論上，馬尾病變可能造成神經性膀胱功能障礙，而抗蕈毒鹼藥物可阻斷逼尿肌上的 M3 受體，減少逼尿肌過度活動，因此存在一條可能的機轉連結。

然而這僅是預測層面的推論。抗膽鹼藥物也可能加重尿滯留，而尿滯留正是馬尾症候群的重要安全疑慮，因此此預測的臨床意義需要非常謹慎看待。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-35045 | MEDOCALUM TAB | 複方 | STAR MEDICAL SUPPLIES LTD | 有效 |

<!-- licenses:end -->

此許可證為複方製劑，不能據此推論單一成分 Clidinium 的核准或上市情形。

## 安全性考量

安全性資訊請參考原廠仿單。

僅就藥理特性提醒：抗膽鹼藥物可能加重尿滯留，而尿滯留與馬尾症候群的臨床表現高度相關，若未來要評估此方向，需特別留意。

## 結論與下一步

**決策：Hold**

**理由：**
- 雖然 TxGNN 分數很高（0.9993），但沒有任何臨床試驗或文獻直接研究馬尾症候群，證據等級僅為 L5。
- 抗膽鹼作用可能加重尿滯留，安全疑慮大於潛在效益。

**若要推進需要：**
- 補齊 Clidinium 的作用機轉資料（MOA）
- 取得香港仿單的警語與禁忌資料
- 針對馬尾症候群相關神經性膀胱功能障礙進行文獻與前臨床回顧
- 評估尿滯留風險及相應的安全監測方案

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1200950 (clidinium bromide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200950) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1200950 (clidinium bromide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200950) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

