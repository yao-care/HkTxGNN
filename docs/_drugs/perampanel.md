---
layout: default
title: Perampanel
parent: 僅模型預測 (L5)
nav_order: 681
evidence_level: L5
indication_count: 1
monitor_inn: "PERAMPANEL"
predicted_indications: ["beta-ketothiolase deficiency"]
last_modified_at: 2026-11-24
description: "Perampanel：預測新適應症為β-酮硫解酶缺乏症（證據等級 L5）。原適應症：局部癲癇、局部運動性癲癇"
---

# Perampanel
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

## Perampanel：從局部癲癇到 β-酮硫解酶缺乏症
{: .text-alpha }

## 一句話總結

Perampanel 是一種抗癲癇藥物，原本用於局部癲癇（知識圖譜中記錄為 partial epilepsy 與 partial motor epilepsy）。
TxGNN 模型預測它可能對 **β-酮硫解酶缺乏症 (beta-ketothiolase deficiency)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 局部癲癇、局部運動性癲癇（來自知識圖譜記錄；香港許可證未載明核准適應症文字） |
| 預測新適應症 | β-酮硫解酶缺乏症 |
| TxGNN 預測分數 | 0.9979 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 7 張／共 7 張） |
| 許可證數 | 7 張（有效 7 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Perampanel 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Perampanel是突觸後神經元上離子型α-胺基-3-羥基-5-甲基-4-異噁唑丙酸（AMPA）麩胺酸受體的非競爭性拮抗劑。麩胺酸是中樞神經系統中主要的興奮性神經傳導物質，與多種因神經元過度興奮所引起的神經系統疾病有關。」英文原文："Perampanel is a non-competitive antagonist of the ionotropic α-amino-3-hydroxy-5-methyl-4-isoxazolepropionic acid (AMPA) glutamate receptor on post-synaptic neurons. Glutamate is the primary excitatory neurotransmitter in the central nervous system and is implicated in a number of neurological disorders caused by neuronal over excitation."（[DailyMed: Fycompa (perampanel) prescribing information, Eisai Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=71cf3309-e182-473c-8b0b-280cabd0e122)，版本日期 2022-12-28；查閱日期 2026-11-19）。根據已知資訊，perampanel 是選擇性、非競爭性的 AMPA 型麩胺酸受體拮抗劑，用於控制癲癇發作。

β-酮硫解酶缺乏症（ACAT1/T2 缺乏）是異白胺酸與酮體代謝的先天性代謝異常，特徵為反覆發作的酮酸中毒，嚴重發作後可能留下神經學後遺症。

AMPA 受體拮抗作用與這個酵素缺陷之間，目前**沒有已確立的直接生物學連結**。可能的關聯只能是間接的，例如控制代謝危機後的癲癇發作，或減輕興奮性毒性傷害，但這些都屬推測。0.9979 的高分來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非生物學證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-62764 | FYCOMPA TABLETS 6MG | 單一成分 | EISAI (HONG KONG) COMPANY LIMITED | 有效 |
| HK-62762 | FYCOMPA TABLETS 4MG | 單一成分 | EISAI (HONG KONG) COMPANY LIMITED | 有效 |
| HK-62763 | FYCOMPA TABLETS 2MG | 單一成分 | EISAI (HONG KONG) COMPANY LIMITED | 有效 |
| HK-62761 | FYCOMPA TABLETS 8MG | 單一成分 | EISAI (HONG KONG) COMPANY LIMITED | 有效 |
| HK-67556 | FYCOMPA ORAL SUSPENSION 0.5MG/ML | 單一成分 | EISAI (HONG KONG) COMPANY LIMITED | 有效 |

上表列出其中 5 張（共 7 張）。

<!-- licenses:end -->

香港含本藥成分的許可證皆為單一成分製劑，上表列出部分，未列的包括 FYCOMPA TABLETS 12MG（HK-62759）與 10MG（HK-62760）。

<!-- review:begin hk-lic-20261201s-perampanel-1 -->

> **查核更正（2026-12-01）**：原文為「共 7 張單一成分許可證，上表列出其中 5 張，其餘為 FYCOMPA TABLETS 12MG（HK-62759）與 10MG（HK-62760）。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-perampanel-1 -->

## 安全性考量

- **藥物交互作用**：已查得 56 筆交互作用紀錄，以下為部分例子：
  - 中度：Morphine、Codeine、Hydrocodone、Opium（鴉片類）、Dexamethasone、Metoclopramide、Promethazine、Chlorpheniramine、Dextromethorphan、Chloroquine、Hydroxychloroquine、Dronabinol、Nabilone、Ethanol
  - 輕度：Clarithromycin

  多項中度交互作用涉及中樞神經抑制藥物，合併使用時需留意嗜睡與鎮靜加成。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 僅有 TxGNN 模型的高分預測，沒有任何直接研究該疾病的臨床試驗或文獻，證據等級為 L5。
- 機轉上沒有明確的連結，目前不足以支持推進。

**若要推進需要：**
- 補充 perampanel 的作用機轉資料，並分析其與異白胺酸／酮體代謝的可能關聯
- 進行前臨床或機轉研究，驗證 AMPA 受體拮抗對該疾病神經後遺症的作用
- 取得香港仿單的警語與禁忌症資料，完成安全性篩檢
- 評估此罕見代謝疾病的病人族群與可行的臨床研究設計

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Fycompa (perampanel) prescribing information, Eisai Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=71cf3309-e182-473c-8b0b-280cabd0e122) |
| 2026-12-01 | 「共 7 張單一成分，列 5 張，其餘為…」→「皆單一成分，上表列部分，未列的包括…」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

