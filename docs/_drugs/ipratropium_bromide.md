---
layout: default
title: Ipratropium Bromide
parent: 僅模型預測 (L5)
nav_order: 567
evidence_level: L5
indication_count: 9
drugbank_id: DB00332
monitor_inn: "Ipratropium"
predicted_indications: ["nasal cavity disease", "pharyngitis", "acute laryngopharyngitis", "respiratory malformation", "papillary conjunctivitis", "Rienhoff syndrome", "tracheal disease", "anaphylaxis", "food-dependent exercise-induced anaphylaxis"]
last_modified_at: 2026-12-22
description: "Ipratropium Bromide：預測新適應症為鼻腔疾病 (nasal cavity disease)（證據等級 L5）。香港藥劑製品註冊：7 張（有效 7 張）"
---

# Ipratropium Bromide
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

## Ipratropium Bromide: 鼻腔疾病 (nasal cavity disease)
{: .text-alpha }

## 一句話總結

Ipratropium Bromide 是一種吸入型抗膽鹼藥物，在香港已有多張許可證並上市。
TxGNN 模型預測它可能對**鼻腔疾病 (nasal cavity disease)** 有效，
但目前**沒有臨床試驗**，僅有 **2 篇文獻**，且都沒有直接測試 ipratropium 對此疾病的療效，證據主要來自模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 鼻腔疾病 (nasal cavity disease) |
| TxGNN 預測分數 | 0.9986 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 7 張／共 7 張） |
| 許可證數 | 7 張（有效 7 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ipratropium Bromide 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Ipratropium bromide是一種抗膽鹼（副交感神經阻斷）藥物；根據動物研究，其似乎通過拮抗乙醯膽鹼（肺部神經肌肉接頭釋放的傳遞物質）的作用，抑制迷走神經介導的反射。抗膽鹼藥物可防止因乙醯膽鹼與支氣管平滑肌上的毒蕈鹼受體相互作用而引起的細胞內Ca++濃度升高。」英文原文："Ipratropium bromide is an anticholinergic (parasympatholytic) agent which, based on animal studies, appears to inhibit vagally-mediated reflexes by antagonizing the action of acetylcholine, the transmitter agent released at the neuromuscular junctions in the lung. Anticholinergics prevent the increases in intracellular concentration of Ca++ which is caused by interaction of acetylcholine with the muscarinic receptors on bronchial smooth muscle."（[DailyMed: Atrovent Hfa (ipratropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=170e98ef-5560-4068-be7d-e649068eb884)，版本日期 2025-11-05；查閱日期 2026-12-22）。根據已知資訊，Ipratropium 屬於毒蕈鹼受體拮抗劑，可降低膽鹼介導的腺體分泌，進而減少流鼻水等分泌症狀。

從機轉上看，鼻腔黏膜的分泌受膽鹼神經調控，阻斷毒蕈鹼受體在理論上可緩解鼻水過多，因此對鼻腔疾病的預測有一定合理性。

不過，資料中的兩篇文獻並未直接檢驗 ipratropium 對此預測疾病的療效。一篇是以水凝膠遞送 ipratropium 治療過敏性鼻炎的前臨床研究（過敏性鼻炎只是鼻腔疾病的一種，並非預測疾病本身）；另一篇是巴金森氏症鼻內給藥療法的回顧，與本藥無直接關係。因此，這個極高的預測分數目前沒有直接的臨床資料支持，證據等級依規則只能定為 L5。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [39047643](https://pubmed.ncbi.nlm.nih.gov/39047643/) | 2024 | 前臨床研究 | Colloids and Surfaces B: Biointerfaces | 以活性氧反應型水凝膠遞送 ipratropium，針對過敏性鼻炎抑制 MUC5AC，希望減少頻繁噴鼻與黏膜刺激 |
| [42524014](https://pubmed.ncbi.nlm.nih.gov/42524014/) | 2026 | Review | Advanced Pharmaceutical Bulletin | 回顧巴金森氏症的鼻內給藥臨床研究，與 ipratropium 無直接關聯 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-23564 | ATROVENT SOLN FOR INHALATION 0.025% | 單一成分 | BOEHRINGER INGELHEIM (HK) LTD | 有效 |
| HK-36372 | ATROVENT SOLN FOR INHALATION 500MCG/2ML | 單一成分 | BOEHRINGER INGELHEIM (HK) LTD | 有效 |
| HK-50402 | ATROVENT M/D INHALER 20MCG/PUFF-CFC FREE | 單一成分 | BOEHRINGER INGELHEIM (HK) LTD | 有效 |
| HK-51066 | IPRAVENT INHALER 20MCG/DOSE | 單一成分 | CONTROLLED MEDICATIONS LIMITED | 有效 |
| HK-62900 | IPRATROPIUM BROMIDE ALDO-UNION INHALER 20MCG/ACTUATION | 單一成分 | MEKIM LTD | 有效 |

上表列出其中 5 張（共 7 張）。

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
目前沒有任何研究直接檢驗 ipratropium 對鼻腔疾病的效果，預測分數雖高，但缺乏臨床資料支持，只能維持在模型預測階段。

**若要推進需要：**
- 取得並整理香港原廠仿單的警語與禁忌資料
- 補充詳細的作用機轉資料
- 搜尋或設計直接評估 ipratropium 用於鼻腔疾病（如流鼻水相關症狀）的臨床研究
- 釐清此預測所指的具體鼻腔疾病類型與給藥途徑（如鼻噴劑）是否與現有香港劑型相容

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Atrovent Hfa (ipratropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=170e98ef-5560-4068-be7d-e649068eb884) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Atrovent Hfa (ipratropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=170e98ef-5560-4068-be7d-e649068eb884) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

