---
layout: default
title: Morphine
parent: 僅模型預測 (L5)
nav_order: 599
drugbank_id: DB00295
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Morphine"
predicted_indications: ["myofascial pain syndrome", "manic bipolar affective disorder", "Tourette syndrome", "restless legs syndrome", "attention deficit hyperactivity disorder, inattentive type", "migraine disorder", "trichotillomania", "methemoglobinemia", "migraine with brainstem aura", "specific developmental disorder"]
description: "Morphine：預測新適應症為肌筋膜疼痛症候群 (myofascial pain syndrome)（證據等級 L5）。香港藥劑製品註冊：15 張（有效 15 張）"
---

# Morphine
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

## Morphine: 肌筋膜疼痛症候群 (myofascial pain syndrome)
{: .text-alpha }

## 一句話總結

Morphine 是 μ 型鴉片受體促效劑，屬於強效鴉片類止痛藥。
TxGNN 模型預測它可能對**肌筋膜疼痛症候群 (myofascial pain syndrome)** 有效，
但目前**沒有直接研究此疾病與 morphine 的臨床試驗或文獻**，證據等級為 L5，僅屬模型預測。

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

根據美國 FDA 核准的 Morphine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Morphine為一種完全類鴉片促效劑，對μ類鴉片受體具相對選擇性，但在較高劑量下亦可與其他類鴉片受體結合。Morphine的主要治療作用為止痛。如同所有完全類鴉片促效劑，morphine的止痛作用並無天花板效應。」英文原文："Morphine is a full opioid agonist and is relatively selective for the mu-opioid receptor, although it can bind to other opioid receptors at higher doses. The principal therapeutic action of morphine is analgesia. Like all full opioid agonists, there is no ceiling effect for analgesia with morphine."（[DailyMed: Ms Contin (morphine sulfate) prescribing information, Rhodes Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c354b3bf-86c0-4bb8-8b1f-be2164942698)，版本日期 2026-08-14；查閱日期 2026-11-19）。已知 morphine 是 μ 鴉片受體促效劑，具確立的中樞止痛作用，因此在疼痛類疾病上有表面上的關聯。

然而，肌筋膜疼痛主要屬於周邊、肌肉骨骼性的疼痛，鴉片類藥物並非標準治療。此外，蒐集到的文獻多為間接證據，例如顳顎關節功能障礙的長期鴉片使用評論、脊椎融合術後的肌筋膜浸潤止痛，以及手術期疼痛研究，並未直接檢驗 morphine 治療肌筋膜疼痛症候群。因此，這項預測的機轉支持相當有限。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

以下文獻僅與疼痛或鴉片類使用間接相關，並非直接針對 morphine 治療肌筋膜疼痛症候群的研究。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [39793344](https://pubmed.ncbi.nlm.nih.gov/39793344/) | 2025 | RCT | Eur J Obstet Gynecol Reprod Biol | 評估陰部神經阻斷是否改善肌筋膜骨盆疼痛注射肉毒桿菌素後的術後疼痛（非 morphine 研究） |
| [41664327](https://pubmed.ncbi.nlm.nih.gov/41664327/) | 2026 | RCT | Asian Spine J | 比較 dexmedetomidine 加 morphine 與 ropivacaine 用於胸腰椎融合術的肌筋膜浸潤，屬術後疼痛，並非肌筋膜疼痛症候群 |
| [17870625](https://pubmed.ncbi.nlm.nih.gov/17870625/) | 2008 | RCT | Eur J Pain | 比較硬膜外止痛與肋間神經冷凍止痛用於開胸術後疼痛 |
| [21419546](https://pubmed.ncbi.nlm.nih.gov/21419546/) | 2011 | Review | J Oral Maxillofac Surg | 顳顎關節功能障礙長期使用鴉片類藥物的證據既不能支持也不能否定 |
| [16967674](https://pubmed.ncbi.nlm.nih.gov/16967674/) | 2006 | Review | J Calif Dent Assoc | 以口服藥、輸注與注射用於口顏面疼痛的鑑別診斷 |
| [16713811](https://pubmed.ncbi.nlm.nih.gov/16713811/) | 2006 | Review | J Oral Maxillofac Surg | 顳顎關節抽吸沖洗後關節內注射 morphine 的臨床做法 |
| [35066974](https://pubmed.ncbi.nlm.nih.gov/35066974/) | 2022 | Cohort | Pain Pract | 結構化伸展運動計畫對「遺留性疼痛」患者肌筋膜疼痛與鴉片類用量的影響 |
| [21691691](https://pubmed.ncbi.nlm.nih.gov/21691691/) | 2011 | Cohort | Rev Assoc Med Bras | 56 位脊椎手術失敗疼痛症候群患者的治療描述 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-28287 | MORPHINE SULPHATE INJ 10MG/ML (B. BRAUN) | 單一成分 | DCH AURIGA (HONG KONG) LIMITED - UNIVERSAL DIVISION | 有效 |
| HK-64596 | OMORFATE ORAL SOLUTION 5MG/5ML | 單一成分 | BRIGHT FUTURE PHARMACEUTICALS FACTORY O/B BRIGHT FUTURE PHARMACEUTICAL… | 有效 |
| HK-64155 | UNI-MORPHINE SYRUP (ALCOHOL FREE) 50MG/5ML | 單一成分 | EUROPHARM LAB CO LTD | 有效 |
| HK-45210 | MST CONTINUS TAB 10MG-PROLONGED RELEASE | 單一成分 | DKSH HONG KONG LIMITED | 有效 |
| HK-40464 | MORPHINE SULPHATE INJ 10MG/ML | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 15 張）。

<!-- licenses:end -->

## 安全性考量

- **藥物交互作用**（共 100 筆交互作用紀錄，以下為部分重大等級）：Fentanyl、Dihydrocodeine、Codeine、Tramadol、Dichloralphenazone、Butalbital、Ethanol、Alprazolam。與其他中樞神經抑制劑、鴉片類或酒精併用，可能加重呼吸抑制與鎮靜。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何研究直接檢驗 morphine 於肌筋膜疼痛症候群，所引用的隨機試驗涉及的是脊椎融合術後疼痛，因此證據等級為 L5，僅為模型預測。
- 肌筋膜疼痛以周邊肌肉骨骼機轉為主，鴉片類並非標準治療，且有依賴與濫用風險。

**若要推進需要：**
- 取得針對肌筋膜疼痛症候群直接評估 morphine 的臨床研究，或先有機轉層面的支持
- 與非鴉片類標準治療比較療效與風險
- 完整的作用機轉資料與仿單警語、禁忌症
- 評估長期使用的依賴、耐受與痛覺過敏風險

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Ms Contin (morphine sulfate) prescribing information, Rhodes Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c354b3bf-86c0-4bb8-8b1f-be2164942698) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

