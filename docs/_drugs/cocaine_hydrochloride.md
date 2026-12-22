---
layout: default
title: Cocaine Hydrochloride
parent: 僅模型預測 (L5)
nav_order: 264
evidence_level: L5
indication_count: 10
drugbank_id: DB00907
monitor_inn: "Cocaine"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "papillary conjunctivitis", "rhinitis", "irritable bowel syndrome", "anaphylaxis", "neurocirculatory asthenia", "atopic conjunctivitis", "food-dependent exercise-induced anaphylaxis", "pharyngitis"]
last_modified_at: 2026-12-22
description: "Cocaine Hydrochloride：預測新適應症為馬尾症候群 (cauda equina syndrome)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Cocaine Hydrochloride
{: .fs-9 }

證據等級: **L5** | 預測適應症: **10** 個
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

## Cocaine Hydrochloride: 馬尾症候群 (cauda equina syndrome)
{: .text-alpha }

## 一句話總結

Cocaine Hydrochloride 是一種局部麻醉劑，同時具有單胺再攝取抑制作用，在香港以眼／鼻滴劑劑型登記。
TxGNN 模型預測它可能對**馬尾症候群 (cauda equina syndrome)** 有效，
但目前**沒有臨床試驗**，僅有 **1 篇**病例報告／回顧文獻，且內容並非探討可莉可因的治療效果，證據僅限於模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 馬尾症候群 (cauda equina syndrome) |
| TxGNN 預測分數 | 0.9998 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Cocaine Hydrochloride 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Cocaine hydrochloride 是一種酯類局部麻醉劑。Cocaine hydrochloride 經由可逆性阻斷鈉離子通道，並阻止產生動作電位所需的鈉離子傳導度短暫上升，而阻止神經纖維的傳導。」英文原文："Cocaine hydrochloride is a local anesthetic of the ester type. Cocaine hydrochloride prevents conduction in nerve fibers by reversibly blocking sodium channels and preventing the transient rise in sodium conductance necessary for generation of an action potential."（[DailyMed: Goprelto (cocaine hydrochloride) prescribing information, LXO US Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f897764-fe30-090a-e063-6294a90af106)，版本日期 2024-11-06；查閱日期 2026-12-22）。就已知資訊而言，可卡因屬於局部麻醉劑，並可抑制單胺類神經傳導物質（如正腎上腺素）的再攝取，具有局部血管收縮與麻醉作用。

然而，馬尾症候群主要由椎間盤突出等造成的神經壓迫或發炎所致，局部麻醉劑與血管收縮作用並無法解除這類病因。此外，局部麻醉劑在馬尾區域（例如鞘內暴露後）與神經毒性有關，這與預期的療效方向相反。因此，從機轉上看，**目前找不到可信的連結**，0.9998 的高分僅代表模型預測，不代表臨床可行性。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [31528422](https://pubmed.ncbi.nlm.nih.gov/31528422/) | 2019 | 病例報告／回顧 | Surgical Neurology International | 報告一例遠端馬尾症候群（腰薦椎間盤病變）並回顧文獻，討論此症候群症狀多樣、診斷具挑戰性；內容與可卡因治療無關 |

這篇文獻僅描述馬尾症候群本身，並未研究可卡因的治療效果，因此不構成直接支持證據。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-50765 | COCAINE HCL EYE/NOSE DROPS 5% | 單一成分 | JEAN-MARIE PHARMACAL CO LTD | 有效 |

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

以下為與此預測相關的風險提醒（來自本報告所整理的評估）：
- 局部麻醉劑在馬尾區域可能有神經毒性（例如鞘內暴露後），與預期療效方向相反。
- 可卡因具全身性心血管毒性與濫用風險。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測僅來自模型分數，沒有臨床試驗，唯一的文獻也未研究可卡因的療效。
- 機轉上找不到可信連結，且局部麻醉劑對馬尾區域有潛在神經毒性，風險大於可預期的效益。

**若要推進需要：**
- 取得詳細的作用機轉資料，並釐清與馬尾症候群病理的關聯
- 取得香港衛生署仿單的警語與禁忌症資料，完成安全性篩選
- 先有前臨床研究，評估對神經組織的影響與毒性
- 在任何臨床考慮之前，先評估是否有更安全的既有治療選擇可取代

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Goprelto (cocaine hydrochloride) prescribing information, LXO US Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f897764-fe30-090a-e063-6294a90af106) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Goprelto (cocaine hydrochloride) prescribing information, LXO US Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f897764-fe30-090a-e063-6294a90af106) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

