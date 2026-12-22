---
layout: default
title: Morphine Sulfate
parent: 僅模型預測 (L5)
nav_order: 707
evidence_level: L5
indication_count: 10
drugbank_id: DB00295
monitor_inn: "Morphine"
predicted_indications: ["myofascial pain syndrome", "manic bipolar affective disorder", "Tourette syndrome", "restless legs syndrome", "attention deficit hyperactivity disorder, inattentive type", "migraine disorder", "trichotillomania", "methemoglobinemia", "migraine with brainstem aura", "specific developmental disorder"]
last_modified_at: 2026-12-22
description: "Morphine Sulfate：預測新適應症為肌筋膜疼痛症候群 (myofascial pain syndrome)（證據等級 L5）。香港藥劑製品註冊：15 張（有效 15 張）"
---

# Morphine Sulfate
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

## Morphine Sulfate: 肌筋膜疼痛症候群 (myofascial pain syndrome)
{: .text-alpha }

## 一句話總結

Morphine Sulfate（硫酸嗎啡）是一種 μ-類鴉片受體促效劑，屬於強效鎮痛藥。
TxGNN 模型預測它可能對**肌筋膜疼痛症候群 (myofascial pain syndrome)** 有效，
但目前**沒有相關臨床試驗**，僅有 **10 篇間接文獻**，且多為其他疼痛情境的研究，證據偏弱。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 肌筋膜疼痛症候群 (myofascial pain syndrome) |
| TxGNN 預測分數 | 0.9975 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 15 張／共 15 張） |
| 許可證數 | 15 張（有效 15 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Morphine Sulfate 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Morphine為一種完全類鴉片促效劑，對μ類鴉片受體具相對選擇性，但在較高劑量下亦可與其他類鴉片受體結合。Morphine的主要治療作用為止痛。如同所有完全類鴉片促效劑，morphine的止痛作用並無天花板效應。」英文原文："Morphine is a full opioid agonist and is relatively selective for the mu-opioid receptor, although it can bind to other opioid receptors at higher doses. The principal therapeutic action of morphine is analgesia. Like all full opioid agonists, there is no ceiling effect for analgesia with morphine."（[DailyMed: Morphine Sulfate Extended Release (morphine sulfate) prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f915420d-981d-455b-b4cf-67c8e201a136)，版本日期 2026-11-24；查閱日期 2026-12-22）。嗎啡是已知的 μ-類鴉片受體促效劑，鎮痛作用確立，因此與疼痛類疾病在生物學上有合理的關聯。

然而，肌筋膜疼痛主要與周邊及中樞敏化有關，對類鴉片藥物的反應有限，一般也不鼓勵長期使用類鴉片。蒐集到的文獻多為間接證據，例如顳顎關節功能障礙中的類鴉片使用、神經阻斷與術後鎮痛等。

其中最接近的是一篇 2026 年的雙盲隨機試驗，比較 dexmedetomidine 加嗎啡與單純 ropivacaine 用於脊椎融合術的肌筋膜浸潤。但該研究針對的是術後鎮痛，並非肌筋膜疼痛症候群本身，因此不能視為直接支持此預測的證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [41664327](https://pubmed.ncbi.nlm.nih.gov/41664327/) | 2026 | RCT（雙盲） | Asian Spine J | 比較 dexmedetomidine＋嗎啡與單純 ropivacaine 用於胸腰椎融合術的肌筋膜浸潤；屬術後情境，無法直接推論至肌筋膜疼痛症候群 |
| [21419546](https://pubmed.ncbi.nlm.nih.gov/21419546/) | 2011 | Review | J Oral Maxillofac Surg | 顳顎關節功能障礙長期使用類鴉片的證據既不能支持也不能否定；其他慢性非癌痛有支持證據 |
| [16713811](https://pubmed.ncbi.nlm.nih.gov/16713811/) | 2006 | Review | J Oral Maxillofac Surg | 顳顎關節灌洗後關節內注射嗎啡，用於難治性疼痛 |
| [16967674](https://pubmed.ncbi.nlm.nih.gov/16967674/) | 2006 | Review | J Calif Dent Assoc | 以口服藥物、輸注與注射輔助鑑別診斷顏面疼痛 |
| [35066974](https://pubmed.ncbi.nlm.nih.gov/35066974/) | 2022 | Cohort | Pain Pract | 結構化伸展運動對「遺留疼痛」患者肌筋膜疼痛緩解與類鴉片用量的影響（回溯性） |
| [39793344](https://pubmed.ncbi.nlm.nih.gov/39793344/) | 2025 | Clinical study | Eur J Obstet Gynecol Reprod Biol | 陰部神經阻斷是否改善肌筋膜骨盆痛 botulinum toxin 注射後的疼痛 |
| [17870625](https://pubmed.ncbi.nlm.nih.gov/17870625/) | 2008 | Clinical study | Eur J Pain | 硬膜外鎮痛與肋間神經冷凍鎮痛用於開胸術後疼痛的比較 |
| [21691691](https://pubmed.ncbi.nlm.nih.gov/21691691/) | 2011 | Descriptive study | Rev Assoc Med Bras | 56 位脊椎手術失敗疼痛症候群患者的治療描述 |
| [15176410](https://pubmed.ncbi.nlm.nih.gov/15176410/) | 2004 | Case series | Nervenarzt | 以肉毒桿菌毒素 A 長期治療幻肢痛與殘肢痛 |
| [7478690](https://pubmed.ncbi.nlm.nih.gov/7478690/) | 1995 | Animal study | Pain | 大鼠人工輸尿管結石模型中的內臟痛與腰部肌肉牽涉性痛覺過敏 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-28287 | MORPHINE SULPHATE INJ 10MG/ML (B. BRAUN) | 單一成分 | DCH AURIGA (HONG KONG) LIMITED - UNIVERSAL DIVISION | 有效 |
| HK-40464 | MORPHINE SULPHATE INJ 10MG/ML | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-45210 | MST CONTINUS TAB 10MG-PROLONGED RELEASE | 單一成分 | DKSH HONG KONG LIMITED | 有效 |
| HK-45211 | MST CONTINUS TAB 30MG-PROLONGED RELEASE | 單一成分 | DKSH HONG KONG LIMITED | 有效 |
| HK-46999 | MORPHINE SYR (ALCOHOL FREE) 5MG/5ML | 單一成分 | EUROPHARM LAB CO LTD | 有效 |

上表列出其中 5 張（共 15 張）。

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
沒有任何臨床試驗直接研究嗎啡用於肌筋膜疼痛症候群，現有文獻多為間接證據，因此證據等級僅能判定為 L5。此外，肌筋膜疼痛對類鴉片反應有限，長期使用類鴉片本身有風險，目前不宜推進。

**若要推進需要：**
- 直接針對肌筋膜疼痛症候群的嗎啡對照臨床試驗，或可靠的觀察性研究
- 補齊嗎啡的作用機轉資料，並說明其在此疾病中的機轉依據
- 取得香港原廠仿單的警語與禁忌資料，完成安全性評估
- 評估依賴、濫用及長期使用風險，並與非類鴉片療法比較

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Morphine Sulfate Extended Release (morphine sulfate) prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f915420d-981d-455b-b4cf-67c8e201a136) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Morphine Sulfate Extended Release (morphine sulfate) prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f915420d-981d-455b-b4cf-67c8e201a136) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

