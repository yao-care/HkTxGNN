---
layout: default
title: Clindamycin Phosphate
parent: 僅模型預測 (L5)
nav_order: 244
evidence_level: L5
indication_count: 6
drugbank_id: DB01190
monitor_inn: "Clindamycin"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "exposure keratitis", "non-human animal disease", "neurotrophic keratopathy", "epidemic keratoconjunctivitis", "postmenopausal atrophic vaginitis"]
last_modified_at: 2026-12-23
description: "Clindamycin Phosphate：預測新適應症為點狀上皮角膜結膜炎 (punctate epithelial keratoconjunctivitis)（證據等級 L5）。香港藥劑製品註冊：82 張（有效 81 張）"
---

# Clindamycin Phosphate
{: .fs-9 }

證據等級: **L5** | 預測適應症: **6** 個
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

## Clindamycin Phosphate: 點狀上皮角膜結膜炎 (punctate epithelial keratoconjunctivitis)
{: .text-alpha }

## 一句話總結

Clindamycin Phosphate 是一種林可醯胺類抗生素，在香港有外用及注射、口服等多種劑型上市。
TxGNN 模型預測它可能對**點狀上皮角膜結膜炎 (punctate epithelial keratoconjunctivitis)** 有效，
但目前針對這個疾病**沒有任何臨床試驗或文獻**支持，屬於純模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 點狀上皮角膜結膜炎 (punctate epithelial keratoconjunctivitis) |
| TxGNN 預測分數 | 0.9997 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 81 張／共 82 張） |
| 許可證數 | 82 張（有效 81 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Clindamycin Phosphate 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Clindamycin 經由與核糖體 50S 次單元的 23S RNA 結合而抑制細菌蛋白質合成。Clindamycin 具抑菌作用。」英文原文："Clindamycin inhibits bacterial protein synthesis by binding to the 23S RNA of the 50S subunit of the ribosome. Clindamycin is bacteriostatic."（[DailyMed: Cleocin Phosphate (clindamycin phosphate) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=05a75685-0af5-407c-ac57-e380c882b49d)，版本日期 2026-07-29；查閱日期 2026-12-22）。根據已知資訊，Clindamycin Phosphate 是抗菌藥物，已有多種外用、注射與口服製劑在香港上市。其抗菌特性在機轉上可能適用於部分眼表感染性疾病，但這僅是推論。

點狀上皮角膜結膜炎屬於眼表疾病，成因可能涉及感染或發炎。目前沒有資料顯示 clindamycin 與此疾病的直接關聯，也沒有眼用劑型的上市資料，因此這個預測仍需要實際研究來驗證。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

（資料中僅有針對其他疾病的文獻，例如動物的艱難梭菌研究，與本預測疾病無直接關聯，故不列入。）

## 香港上市資訊

主要單方製劑如下（核准適應症文字在本地資料中未記錄）：

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-00438 | DALACIN C CAP 150 MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-00485 | DALACIN C PHOSPH STERILE SOLN 300MG/2ML | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-31425 | DALACIN T TOPICAL LOTION 1% | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-37199 | DALACIN T TOPICAL GEL 1% | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-38210 | EUROCIN-A TOPICAL SOLUTION 1% | 單一成分 | EUROPHARM LAB CO LTD | 有效 |

上表列出其中 5 張（共 82 張）。

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
TxGNN 分數雖高（0.9997），但針對點狀上皮角膜結膜炎沒有任何臨床試驗或文獻，目前只有模型預測，證據等級為 L5。此外，也缺乏作用機轉與安全性資料，現階段不宜推進。

**若要推進需要：**
- 補充作用機轉資料，並分析其與點狀上皮角膜結膜炎病理的關聯
- 搜尋並評估針對此疾病的臨床前或臨床研究
- 取得原廠仿單的警語與禁忌資訊，完成安全性評估
- 評估給藥途徑的可行性，因為目前沒有眼用劑型的上市資料

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Cleocin Phosphate (clindamycin phosphate) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=05a75685-0af5-407c-ac57-e380c882b49d) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Cleocin Phosphate (clindamycin phosphate) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=05a75685-0af5-407c-ac57-e380c882b49d) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

