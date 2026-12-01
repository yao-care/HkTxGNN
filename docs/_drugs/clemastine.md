---
layout: default
title: Clemastine
parent: 僅模型預測 (L5)
nav_order: 207
evidence_level: L5
indication_count: 3
monitor_inn: "CLEMASTINE"
predicted_indications: ["nasal cavity disease", "recalcitrant atopic dermatitis", "IgE responsiveness, atopic"]
last_modified_at: 2026-11-24
description: "Clemastine：預測新適應症為鼻腔疾病 (nasal cavity disease)（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Clemastine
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

## Clemastine：第一代 H1 抗組織胺 → 鼻腔疾病 (nasal cavity disease)
{: .text-alpha }

## 一句話總結

Clemastine 是第一代 H1 抗組織胺，並帶有抗膽鹼作用。
TxGNN 模型預測它可能對**鼻腔疾病 (nasal cavity disease)** 有效，
但目前**沒有臨床試驗，也沒有檢索到相關文獻**，僅有模型預測支持。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 鼻腔疾病 (nasal cavity disease) |
| TxGNN 預測分數 | 0.9987 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Clemastine 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Clemastine fumarate 是一種抗組織胺藥，具有抗膽鹼（乾燥）及鎮靜副作用。抗組織胺藥似乎是與組織胺競爭效應細胞上的細胞受體位點。Clemastine fumarate 抗組織胺作用本身持續時間長的特性，已在風疹塊及紅暈研究中獲得證實。」英文原文："Clemastine fumarate is an antihistamine with anticholinergic (drying) and sedative side effects. Antihistamines appear to compete with histamine for cell receptor sites on effector cells. The inherently long duration of antihistaminic effects of clemastine fumarate has been demonstrated in wheal and flare studies."（[DailyMed: Clemsza (clemastine fumarate) prescribing information, IPG Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9a35ed77-e35c-4c54-ad7f-1b92e450fa20)，版本日期 2026-10-05；查閱日期 2026-11-19）。根據已知資訊，Clemastine 屬於第一代 H1 受體拮抗劑，同時具有抗膽鹼作用。H1 受體阻斷可減少組織胺引起的鼻癢、打噴嚏與流鼻水；抗膽鹼作用則可進一步減少鼻分泌物。

「鼻腔疾病」是範圍很廣的分類，與過敏性鼻炎、血管運動性鼻炎等以流鼻水、打噴嚏為主的症狀有機轉上的重疊，因此模型給出高分在機轉上可以理解。

不過，這個詞彙過於籠統，無法支持實質的證據評估。目前沒有任何研究直接針對此預測疾病，所以證據等級為 L5。若要進一步評估，需先界定較具體的子適應症。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-49809 | CLEMASTINE TAB 1MG (CHIN TENG) | 單一成分 | HITPHARM PHARMACEUTICAL CO LTD | 有效 |
| HK-50305 | ZEMIN TAB 1MG | 單一成分 | YAT SENG TRADING CO | 有效 |

<!-- licenses:end -->

## 安全性考量

- **藥物交互作用**：本報告彙整的資料顯示有 100 筆交互作用紀錄，以下為其中部分：
  - **重大 (Major)**：Potassium citrate、Potassium chloride
  - **中度 (Moderate)**：Hyoscyamine、Atropine、Scopolamine、Glycopyrronium、Dicyclomine、Propantheline 等抗膽鹼藥物（可能加成抗膽鹼作用）；Morphine、Loperamide、Opium 等鴉片類藥物；Dronabinol、Nabilone；Metoclopramide；Eluxadoline

- **需謹慎的疾病族群**：本報告彙整的資料顯示，下列疾病族群可能不適合使用此藥（非來自仿單文字，需對照原廠仿單確認）：高血壓、高眼壓、狹角（閉角）青光眼、消化性潰瘍、良性前列腺增生、膀胱頸阻塞、甲狀腺機能亢進（含葛瑞夫茲氏病、甲狀腺毒症）。

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高 (0.9987)，但沒有任何臨床試驗或文獻直接研究此疾病，證據等級為 L5。
- 「鼻腔疾病」過於籠統，無法形成可驗證的臨床假設。

**若要推進需要：**
- 界定具體的子適應症（例如特定類型的鼻炎或鼻部症狀）
- 補充詳細的作用機轉資料
- 針對界定後的適應症進行文獻與臨床試驗檢索
- 取得香港原廠仿單，確認警語與禁忌症
- 評估抗膽鹼作用及上述高風險族群的安全性

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Clemsza (clemastine fumarate) prescribing information, IPG Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9a35ed77-e35c-4c54-ad7f-1b92e450fa20) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

