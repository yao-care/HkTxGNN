---
layout: default
title: Atropine Sulfate
parent: 僅模型預測 (L5)
nav_order: 97
evidence_level: L5
indication_count: 2
drugbank_id: DB00572
monitor_inn: "Atropine"
predicted_indications: ["migraine disorder", "migraine with brainstem aura"]
last_modified_at: 2026-12-22
description: "Atropine Sulfate：預測新適應症為偏頭痛 (migraine disorder)（證據等級 L5）。香港藥劑製品註冊：12 張（有效 12 張）"
---

# Atropine Sulfate
{: .fs-9 }

證據等級: **L5** | 預測適應症: **2** 個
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

## Atropine Sulfate: 偏頭痛 (migraine disorder)
{: .text-alpha }

## 一句話總結

Atropine Sulfate 是一種抗膽鹼藥物，在香港以注射劑、眼藥水及複方錠劑等形式上市。
TxGNN 模型預測它可能對**偏頭痛 (migraine disorder)** 有效，
但目前**沒有臨床試驗**，且檢索到的文獻多為前臨床或間接研究，沒有直接評估 atropine 用於偏頭痛的研究。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 偏頭痛 (migraine disorder) |
| TxGNN 預測分數 | 0.9956 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 12 張／共 12 張） |
| 許可證數 | 12 張（有效 12 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Atropine Sulfate 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Atropine 在平滑肌、心肌、分泌腺細胞，以及周邊自主神經節和中樞神經系統的蕈毒鹼型膽鹼受體上，競爭性阻斷乙醯膽鹼的作用，包括有機磷中毒所致過量乙醯膽鹼的作用。」英文原文："Atropine competitively blocks the effects of acetylcholine, including excess acetylcholine due to organophosphorus poisoning, at muscarinic cholinergic receptors on smooth muscle, cardiac muscle, secretory gland cells, and in peripheral autonomic ganglia and the central nervous system."（[DailyMed: Atropen Auto-Injector (atropine) prescribing information, Meridian Medical Technologies LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e2d4307d-da8f-49f5-aac0-02355dd9ffb7)，版本日期 2022-09-15；查閱日期 2026-12-22）。根據已知資訊，atropine 屬於非選擇性蕈毒鹼型乙醯膽鹼受體拮抗劑，機轉上可能影響副交感神經與膽鹼系統的活性。

部分文獻提示膽鹼／副交感系統與偏頭痛病理有關：
- 大鼠研究顯示，刺激蝶腭神經節（副交感）會引起硬腦膜血漿蛋白外滲（PMID 9344563）。
- 腦膜肥大細胞介導的膽鹼調控，與神經性發炎及偏頭痛模型有關（PMID 36485173）。
- 在陣發性偏頭痛樣頭痛（慢性陣發性半側頭痛）病人中，全身性 atropine 可明顯減少發作相關的出汗、流淚與鼻分泌（PMID 2943405）。

由此推論，阻斷蕈毒鹼受體可能減輕副交感驅動的硬腦膜神經性發炎與痛覺傳導。但這些都是動物實驗或間接證據，並沒有研究直接測試 atropine 治療或預防偏頭痛。TxGNN 分數是電腦模型預測，不等於臨床證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

下列文獻與偏頭痛的膽鹼／副交感機轉相關，皆非直接以 atropine 治療偏頭痛的研究：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [36485173](https://pubmed.ncbi.nlm.nih.gov/36485173/) | 2024 | 前臨床／機轉研究 | Eur J Neurosci | 在大鼠偏頭痛模型中，腦膜肥大細胞介導的膽鹼調控參與神經性發炎 |
| [9344563](https://pubmed.ncbi.nlm.nih.gov/9344563/) | 1997 | 前臨床（動物） | Exp Neurol | 刺激副交感蝶腭神經節可引起大鼠硬腦膜血漿蛋白外滲，支持神經性發炎假說 |
| [8930196](https://pubmed.ncbi.nlm.nih.gov/8930196/) | 1996 | 前臨床（動物） | J Pharmacol Exp Ther | 中樞膽鹼系統參與 sumatriptan 在囓齒類的抗痛覺作用 |
| [2943405](https://pubmed.ncbi.nlm.nih.gov/2943405/) | 1986 | 小型臨床生理研究 | Cephalalgia | 4 名慢性陣發性半側頭痛病人，全身性 atropine 明顯降低發作相關的出汗、流淚與鼻分泌 |
| [17186568](https://pubmed.ncbi.nlm.nih.gov/17186568/) | 2007 | 回顧 | J Appl Toxicol | 回顧 atropine 衍生物 anisodamine 的藥理特性，屬一般藥理背景資料 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-08619 | ATROPINE SULPHATE EYE DROPS 1% 'MINIMS' | 單一成分 | BAUSCH & LOMB (HK) LTD | 有效 |
| HK-47097 | ATROPINE SULPHATE INJ 0.6MG/ML | 單一成分 | ATLANTIC PHARMACEUTICAL LIMITED | 有效 |
| HK-59238 | ATROPINE SULPHATE INJ 600MCG/ML | 單一成分 | SINO-ASIA PHARMACEUTICAL SUPPLIES LTD | 有效 |
| HK-59398 | ATROPINE SULPHATE INJ 600 MCG/ML | 單一成分 | AMDIPHARM MERCURY (HONG KONG) LIMITED | 有效 |
| HK-63104 | ATROPINE SULPHATE SOLUTION FOR INJECTION 1MG/ML | 單一成分 | HEALTHCARE PHARMASCIENCE LIMITED | 有效 |

上表列出其中 5 張（共 12 張）。

<!-- licenses:end -->

本地資料共有 12 張許可證，其中 8 張為單方、4 張為複方，皆為有效狀態。以上僅列出 5 張單方許可證。

## 安全性考量

安全性資訊請參考原廠仿單。

另外，atropine 為抗膽鹼藥物，若用於新用途，需特別評估抗膽鹼負擔（如心搏過速、認知影響）及眼部影響（如眼壓升高）。這些在本次檢索的文獻中並未針對偏頭痛用途討論。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗，也沒有直接研究 atropine 用於偏頭痛的文獻；現有證據僅為前臨床與間接機轉研究，因此證據等級為 L5。
- TxGNN 分數 0.9956 僅是模型預測，不能取代臨床證據。

**若要推進需要：**
- 取得作用機轉資料，並釐清蕈毒鹼拮抗在偏頭痛中的作用方向。
- 取得香港仿單的警語與禁忌資料，完成安全性篩選。
- 建立動物模型或小型探索性臨床研究，直接測試 atropine（或其他途徑劑型）對偏頭痛的效果。
- 評估劑型與給藥途徑是否適合偏頭痛用途，並規劃抗膽鹼不良反應的監測方案。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Atropen Auto-Injector (atropine) prescribing information, Meridian Medical Technologies LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e2d4307d-da8f-49f5-aac0-02355dd9ffb7) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Atropen Auto-Injector (atropine) prescribing information, Meridian Medical Technologies LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e2d4307d-da8f-49f5-aac0-02355dd9ffb7) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

