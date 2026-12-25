---
layout: default
title: Ethosuximide
parent: 僅模型預測 (L5)
nav_order: 348
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Ethosuximide：預測新適應症為腎因性抗利尿不適當症候群 (NSIAD)（證據等級 L5）。原適應症：失神發作癲癇 (absence epilepsy)"
monitor_inn: "ETHOSUXIMIDE"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis"]
---

# Ethosuximide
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

## Ethosuximide：從失神發作癲癇到腎因性抗利尿不適當症候群
{: .text-alpha }

## 一句話總結

Ethosuximide 原本用於治療失神發作癲癇 (absence epilepsy)。
TxGNN 模型預測它可能對**腎因性抗利尿不適當症候群 (Nephrogenic Syndrome of Inappropriate Antidiuresis, NSIAD)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，預測僅來自模型運算。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 失神發作癲癇 (absence epilepsy) |
| 預測新適應症 | 腎因性抗利尿不適當症候群 (NSIAD) |
| TxGNN 預測分數 | 0.9991 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ethosuximide 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Ethosuximide 可抑制與意識喪失相關、每秒三次的陣發性棘波與慢波活動，此種活動常見於失神性（小發作）癲癇發作。癲癇樣發作的頻率得以降低，顯然是透過抑制運動皮質及提高中樞神經系統對致痙攣刺激的閾值所致。」英文原文："Ethosuximide suppresses the paroxysmal three cycle per second spike and wave activity associated with lapses of consciousness which is common in absence (petit mal) seizures. The frequency of epileptiform attacks is reduced, apparently by depression of the motor cortex and elevation of the threshold of the central nervous system to convulsive stimuli."（[DailyMed: Zarontin (ethosuximide) prescribing information, Parke-Davis Div of Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e008f33-70a1-4bc6-b3a0-d45214418ab6)，版本日期 2026-05-25；查閱日期 2026-11-19）。一般認為 ethosuximide 會阻斷丘腦神經元的 T 型鈣離子通道，這是它用於失神發作癲癇的基礎。

NSIAD 的成因是血管加壓素 V2 受體 (AVPR2) 的功能獲得性突變，或在部分病例中是 GNAS 突變，導致不依賴血管加壓素的持續抗利尿。目前沒有已知的路徑能把 T 型鈣離子通道阻斷與 AVPR2 訊號異常連結起來。

TxGNN 模型（深度學習）給出的 0.9991 分數，可能反映模型在相關疾病之間學到的相似性，並非生物學證據，也沒有臨床或文獻證據佐證，任何機轉關聯都仍屬假設。另外，ethosuximide 在少數報告中曾與低血鈉或類 SIADH 效應有關，這與 NSIAD 的治療方向相反，需要特別留意。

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
| HK-68479 | ETHOSUXIMIDE CAPSULES 250MG | 單一成分 | W CORPORATION LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-ethosuximide-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Ethosuximide 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | ethosuximide | 1 |
| 註冊證持有商 | W CORPORATION LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-ethosuximide-1 -->

## 安全性考量

- **知識圖譜中的禁忌疾病（非仿單內容）**：焦慮症、神經症、輕鬱症 (dysthymic disorder)、腎臟疾病、輸尿管積膿、血液疾病、肝臟疾病、膽囊疾病、系統性紅斑狼瘡（含兒童型）、嗜中性白血球低下、顆粒球缺乏症、急性間歇性紫質症。
- **藥物交互作用**：共查得 92 筆，以下為部分中度交互作用：
  - 中樞抑制相關：Morphine、Opium、Dronabinol、Nabilone、Promethazine、Chlorpheniramine、Ethanol
  - 其他：Aprepitant、Metoclopramide、Cobicistat、Folic acid、Leucovorin、Levoleucovorin、Deferasirox、Fostamatinib、Chloroquine、Mefloquine、Hydroxychloroquine、Sibutramine

香港仿單的警語與禁忌資料尚未取得，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高，但沒有任何臨床試驗或文獻，證據等級僅為 L5。
- 機轉上沒有合理的連結，且 ethosuximide 可能引起低血鈉或類 SIADH 效應，與 NSIAD 的治療方向可能相反。

**若要推進需要：**
- 取得完整作用機轉資料，並做機轉合理性分析（T 型鈣離子通道與 AVPR2/GNAS 訊號的關聯）。
- 進行前臨床研究（如細胞或動物模型）驗證是否有任何效應。
- 取得香港仿單的警語與禁忌資料，完成安全性篩選。
- 評估 ethosuximide 造成低血鈉或類 SIADH 效應的風險，以及腎臟疾病禁忌對目標族群的影響。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Zarontin (ethosuximide) prescribing information, Parke-Davis Div of Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e008f33-70a1-4bc6-b3a0-d45214418ab6) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

