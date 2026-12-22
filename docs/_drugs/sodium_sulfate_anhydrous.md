---
layout: default
title: Sodium Sulfate Anhydrous
parent: 僅模型預測 (L5)
nav_order: 976
evidence_level: L5
indication_count: 1
drugbank_id: DB09472
monitor_inn: "Sodium sulfate"
predicted_indications: ["dyspepsia"]
last_modified_at: 2026-12-23
description: "Sodium Sulfate Anhydrous：預測新適應症為消化不良 (dyspepsia)（證據等級 L5）。香港藥劑製品註冊：5 張（有效 5 張）"
---

# Sodium Sulfate Anhydrous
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

## Sodium Sulfate Anhydrous: 消化不良 (dyspepsia)
{: .text-alpha }

## 一句話總結

SODIUM SULFATE ANHYDROUS（無水硫酸鈉）是腸道清潔製劑中的複方成分之一。
TxGNN 模型預測它可能對**消化不良 (dyspepsia)** 有效，
但目前**沒有臨床試驗**，且文獻皆為間接相關的前臨床研究，證據僅止於模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 消化不良 (dyspepsia) |
| TxGNN 預測分數 | 0.9909 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 5 張／共 5 張） |
| 許可證數 | 5 張（有效 5 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 polyethylene glycol 3350, sodium sulfate, sodium chloride, potassium chloride, ascorbic acid, sodium ascorbate（含 Sodium Sulfate Anhydrous 的複方） 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「主要作用方式為 polyethylene glycol 3350、sodium sulfate、sodium chloride、potassium chloride、sodium ascorbate 及 ascorbic acid 的滲透作用，可誘發緩瀉效果。」英文原文："The primary mode of action is osmotic action of polyethylene glycol 3350, sodium sulfate, sodium chloride, potassium chloride, sodium ascorbate, and ascorbic acid, which induce a laxative effect."（[DailyMed: Moviprep (polyethylene glycol 3350, sodium sulfate, sodium chloride, potassium chloride, ascorbic acid, sodium ascorbate) prescribing information, Salix Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8ff46193-2a3b-4de0-9572-775dda8cd8b2)，版本日期 2025-10-31；查閱日期 2026-12-22）。根據一般藥理知識（非本次整理資料所提供），硫酸鈉是滲透性瀉劑，用於腸道清潔製劑：吸收不良的硫酸根使水分滯留於腸腔。

這個作用並不針對消化不良的常見成因，例如胃酸、胃動力與胃容受性、內臟高敏感或幽門螺旋桿菌感染。反而，含此成分的腸道清潔方案可能引起噁心、腹脹、腹部不適與嘔吐，這些症狀可能類似或加重消化不良。

因此，就目前資料而言，無法建立可信的機轉關聯。0.9909 的高分只是模型預測，不能視為臨床證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

下列文獻僅在摘要中提及消化不良，或使用硫酸鈉作為動物模型誘導劑，均未直接研究以硫酸鈉治療消化不良。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [36614242](https://pubmed.ncbi.nlm.nih.gov/36614242/) | 2023 | 前臨床 | International journal of molecular sciences | 蒼朮素 (atractylodin) 經 PPARα 活化改善大腸炎；消化不良僅為其傳統用途背景 |
| [33918638](https://pubmed.ncbi.nlm.nih.gov/33918638/) | 2021 | 前臨床 | Molecules | 以葡聚糖硫酸鈉誘發豬腸道損傷，探討對 donepezil 藥動學及胃肌電活動的影響 |
| [40391232](https://pubmed.ncbi.nlm.nih.gov/40391232/) | 2025 | 前臨床 | Journal of inflammation research | 四逆湯經網絡藥理學與動物實驗，探討對潰瘍性大腸炎的作用 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-35934 | KLEAN-PREP | 複方 | TREASURE MOUNTAIN DEVELOPMENT CO LTD | 有效 |
| HK-38577 | PEG-LYTE POWDER FOR ORAL SOLUTION | 複方 | TRENTON-BOMA LTD | 有效 |
| HK-41626 | FORTRANS POWDER FOR ORAL SOL | 複方 | DCH AURIGA (HONG KONG) LIMITED - HEALTHCARE DIVISION | 有效 |
| HK-64391 | GI KLEAN POWDER FOR ORAL SOLUTION | 複方 | ELIXIRPLUS PHARMA COMPANY LIMITED | 有效 |
| HK-68345 | ISOCOLAN POWDER FOR ORAL SOLUTION | 複方 | TREASURE MOUNTAIN DEVELOPMENT CO LTD | 有效 |

<!-- licenses:end -->

以上許可證皆為複方製劑，有效狀態；本地資料未記載其核准適應症文字。

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何直接研究消化不良的臨床試驗或文獻，證據等級為 L5，僅有模型預測。
- 硫酸鈉的滲透性瀉劑作用與消化不良的病理機轉缺乏可信關聯，且含此成分的腸道清潔方案本身可能引起類似消化不良的症狀。

**若要推進需要：**
- 補充作用機轉資料（MOA），並釐清與消化不良的機轉關聯
- 取得香港仿單的警語與禁忌資料，完成安全性篩選
- 找到直接針對消化不良的臨床或臨床前研究；在此之前不建議投入進一步開發

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Moviprep (polyethylene glycol 3350, sodium sulfate, sodium chloride, potassium chloride, ascorbic acid, sodium ascorbate) prescribing information, Salix Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8ff46193-2a3b-4de0-9572-775dda8cd8b2) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Moviprep (polyethylene glycol 3350, sodium sulfate, sodium chloride, potassium chloride, ascorbic acid, sodium ascorbate) prescribing information, Salix Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8ff46193-2a3b-4de0-9572-775dda8cd8b2) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

