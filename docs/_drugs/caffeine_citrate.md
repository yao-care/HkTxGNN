---
layout: default
title: Caffeine Citrate
parent: 僅模型預測 (L5)
nav_order: 169
evidence_level: L5
indication_count: 8
drugbank_id: DB00201
monitor_inn: "Caffeine"
predicted_indications: ["nasal cavity disease", "thrombotic disease", "papillary conjunctivitis", "neuralgia", "glossodynia", "coccygodynia", "trigeminal autonomic cephalalgia", "vein disease"]
last_modified_at: 2026-12-22
description: "Caffeine Citrate：預測新適應症為鼻腔疾病 (nasal cavity disease)（證據等級 L5）。香港藥劑製品註冊：417 張（有效 408 張）"
---

# Caffeine Citrate
{: .fs-9 }

證據等級: **L5** | 預測適應症: **8** 個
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

## Caffeine Citrate: 鼻腔疾病 (nasal cavity disease)
{: .text-alpha }

## 一句話總結

Caffeine Citrate 是一種咖啡因類藥物，在香港已有單一成分的注射與口服溶液許可證。
TxGNN 模型預測它可能對**鼻腔疾病 (nasal cavity disease)** 有效，但目前**沒有臨床試驗**，3 篇相關文獻也都不是直接針對此疾病的治療研究，證據僅止於模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 鼻腔疾病 (nasal cavity disease) |
| TxGNN 預測分數 | 0.9991 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 408 張／共 417 張） |
| 許可證數 | 417 張（有效 408 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Caffeine Citrate 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Caffeine在結構上與其他甲基黃嘌呤類、theophylline及theobromine相關。其為支氣管平滑肌鬆弛劑、中樞神經系統（CNS）興奮劑、心肌興奮劑及利尿劑。雖然caffeine治療早產兒呼吸暫停的作用機轉尚不清楚，但已有數種機轉被提出假說。」英文原文："Caffeine is structurally related to other methylxanthines, theophylline, and theobromine. It is a bronchial smooth muscle relaxant, a CNS stimulant, a cardiac muscle stimulant, and a diuretic. Although the mechanism of action of caffeine in apnea of prematurity is not known, several mechanisms have been hypothesized."（[DailyMed: caffeine citrate prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=21489401-f2a7-47d3-897a-4b7efa04dd7a)，版本日期 2024-04-08；查閱日期 2026-12-22）。根據已知資訊，咖啡因是腺苷受體拮抗劑，同時抑制磷酸二酯酶 (PDE)。

文獻中有一篇回顧提到，人類氣道（含鼻腔）表現苦味受體 (TAS2R)，而咖啡因可活化這類受體。這些受體可能調節纖毛擺動與上呼吸道的先天防禦，但此推論與特定鼻腔疾病的關聯目前仍屬推測。

另一篇鼻用咖啡因凝膠的研究，探討的是睡眠剝奪後的認知改善，屬於給藥途徑的製劑研究，並非治療鼻腔疾病。因此，高預測分數目前沒有臨床資料支持。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [26272040](https://pubmed.ncbi.nlm.nih.gov/26272040/) | 2015 | Review | Pharmacology & Therapeutics | 回顧苦味受體的藥理與其在人類氣道（含鼻腔）的表現與角色 |
| [35579146](https://pubmed.ncbi.nlm.nih.gov/35579146/) | 2022 | 前臨床製劑研究 | Current Drug Delivery | 鼻用咖啡因溫度敏感型原位凝膠，目的為改善睡眠剝奪後的認知，非治療鼻腔疾病 |
| [9751618](https://pubmed.ncbi.nlm.nih.gov/9751618/) | 1998 | 動物研究 | Cancer Research | 紅茶與咖啡因對大鼠菸草致癌物誘發肺癌的抑制作用，與鼻腔疾病無直接關係 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-50322 | CAFFEINE CITRATE INJ 10MG/ML | 單一成分 | JEAN-MARIE PHARMACAL CO LTD | 有效 |
| HK-64696 | PEYONA SOLUTION FOR INFUSION AND ORAL SOLUTION 20MG/ML | 單一成分 | ZENFIELDS (H.K.) LIMITED | 有效 |
| HK-67099 | CAFFEINE CITRATE SOLUTION FOR INJECTION 10MG/1ML | 單一成分 | THE INTERNATIONAL MEDICAL COMPANY LIMITED | 有效 |

上表列出其中 3 張（共 417 張）。

<!-- licenses:end -->

以上為單一成分的有效許可證。另有多張含咖啡因的複方許可證，不能用來代表單一成分藥物的核准或上市情形，故不列入。

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
預測分數雖高，但沒有任何臨床試驗，現有文獻也都不是直接研究咖啡因治療鼻腔疾病，機轉連結仍屬推測，因此證據等級為 L5。

**若要推進需要：**
- 取得詳細的作用機轉資料，釐清咖啡因與特定鼻腔疾病的關聯
- 明確界定要研究的鼻腔疾病類型，並進行直接相關的前臨床或臨床研究
- 取得香港仿單的警語與禁忌資料，完成安全性評估
- 評估給藥途徑（鼻用或全身）的可行性

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: caffeine citrate prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=21489401-f2a7-47d3-897a-4b7efa04dd7a) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: caffeine citrate prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=21489401-f2a7-47d3-897a-4b7efa04dd7a) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

