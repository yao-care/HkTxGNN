---
layout: default
title: Nicardipine Hydrochloride
parent: 僅模型預測 (L5)
nav_order: 729
evidence_level: L5
indication_count: 4
drugbank_id: DB00622
monitor_inn: "Nicardipine"
predicted_indications: ["pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "Braddock syndrome"]
last_modified_at: 2026-12-22
description: "Nicardipine Hydrochloride：預測新適應症為肺高壓（因肺部疾病和/或缺氧所致） (pulmonary hypertension owing to lung disease and/or hypoxia)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Nicardipine Hydrochloride
{: .fs-9 }

證據等級: **L5** | 預測適應症: **4** 個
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

## Nicardipine Hydrochloride: 肺高壓（因肺部疾病和/或缺氧所致） (pulmonary hypertension owing to lung disease and/or hypoxia)
{: .text-alpha }

## 一句話總結

Nicardipine Hydrochloride 是二氫吡啶類鈣離子通道阻斷劑，在香港以注射/輸注溶液形式上市。
TxGNN 模型預測它可能對**肺高壓（因肺部疾病和/或缺氧所致）(pulmonary hypertension owing to lung disease and/or hypoxia)** 有效，
但目前**沒有臨床試驗**，檢索到的文獻也沒有直接研究此疾病的療效，反而出現不利的安全訊號。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 肺高壓（因肺部疾病和/或缺氧所致） (pulmonary hypertension owing to lung disease and/or hypoxia) |
| TxGNN 預測分數 | 0.9926 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Nicardipine Hydrochloride 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Nicardipine抑制鈣離子跨膜流入心肌及平滑肌，而不改變血清鈣濃度。心肌及血管平滑肌的收縮過程，有賴於細胞外鈣離子經由特定離子通道進入這些細胞。」英文原文："Nicardipine inhibits the transmembrane influx of calcium ions into cardiac muscle and smooth muscle without changing serum calcium concentrations. The contractile processes of cardiac muscle and vascular smooth muscle are dependent upon the movement of extracellular calcium ions into these cells through specific ion channels."（[DailyMed: Nicardipine Hydrochloride In Sodium Chloride (nicardipine hydrochloride) prescribing information, WG Critical Care, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9ffe6b6f-b8bc-413f-9bec-7639e9d71d3d)，版本日期 2026-07-31；查閱日期 2026-12-22）。根據已知資訊，nicardipine 屬於二氫吡啶類鈣離子通道阻斷劑，會使血管平滑肌舒張。理論上，這可能降低肺血管阻力，這是模型預測的可能依據。

但在肺部疾病或缺氧的情境下，二氫吡啶類藥物可能削弱缺氧性肺血管收縮反應，使通氣與灌流配對變差，進而加重低血氧。檢索到的文獻中，有一篇 nicardipine 引起急性呼吸衰竭的病例報告，以及一項 VigiBase 藥物警戒研究，顯示二氫吡啶類鈣離子通道阻斷劑與低血氧通報之間存在關聯。這些訊號與預測的新適應症方向相反。

因此，0.9926 的 TxGNN 分數僅是運算預測，沒有臨床資料支持。

**證據等級說明：** 檢索到的文獻多為缺氧相關的基礎實驗、病例報告或其他疾病的研究，沒有任何一項直接研究 nicardipine 用於此肺高壓。依規則，證據等級定為 L5。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

以下為與主題最相關的文獻。這些研究皆未直接評估 nicardipine 治療此肺高壓。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [37309986](https://pubmed.ncbi.nlm.nih.gov/37309986/) | 2023 | 藥物警戒研究 | Clinical Pharmacology and Therapeutics | 二氫吡啶類鈣離子通道阻斷劑可能抑制缺氧性肺血管收縮，與低血氧通報有關聯（不利訊號） |
| [37143457](https://pubmed.ncbi.nlm.nih.gov/37143457/) | 2023 | 病例報告/回顧 | Clinical Case Reports | Nicardipine 可能干擾肺部對缺氧的反應，導致急性呼吸衰竭 |
| [2693295](https://pubmed.ncbi.nlm.nih.gov/2693295/) | 1989 | Review | Fundamental & Clinical Pharmacology | 鈣離子拮抗劑對中樞神經系統的作用，涉及腦缺血、血管痙攣與缺氧 |
| [1735870](https://pubmed.ncbi.nlm.nih.gov/1735870/) | 1992 | Review | Journal of Post Anesthesia Nursing | 術後急性高血壓的成因與處置 |
| [3288055](https://pubmed.ncbi.nlm.nih.gov/3288055/) | 1988 | Review | Annals of the New York Academy of Sciences | 心肌細胞在病理刺激下的損傷與鈣的變化 |
| [7645376](https://pubmed.ncbi.nlm.nih.gov/7645376/) | 1995 | 動物實驗 | Acta Paediatrica Japonica | Nicardipine 對窒息後新生小豬腦血流的影響 |
| [2391009](https://pubmed.ncbi.nlm.nih.gov/2391009/) | 1990 | 小型病例系列 | Developmental Medicine & Child Neurology | 4 名重度窒息新生兒使用 nicardipine 後，部分出現血壓驟降與腦血流速度下降 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66577 | NICARDIPINE AGUETTANT SOLUTION FOR INJECTION/INFUSION 10MG/10ML | 單一成分 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |

<!-- licenses:end -->

## 安全性考量

- 本地資料目前沒有仿單警語、禁忌症與藥物交互作用的記錄，請參考原廠仿單。
- 文獻中的安全訊號：二氫吡啶類鈣離子通道阻斷劑（含 nicardipine）可能在有肺內分流或肺部疾病的患者中加重低血氧，這與預測的新適應症直接相關，需特別留意。
- 新生兒窒息的小型病例系列中，曾出現血壓驟降與皮膚血流明顯下降。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前沒有任何臨床試驗，也沒有直接研究此疾病的文獻，僅有模型預測，證據等級為 L5。
- 文獻反而顯示 nicardipine 可能削弱缺氧性肺血管收縮、加重低血氧，與預測方向相反。

**若要推進需要：**
- 取得詳細的作用機轉資料，並釐清其在肺循環的作用
- 取得香港原廠仿單的警語、禁忌症與適應症資料
- 先進行系統性文獻回顧，評估低血氧風險是否超過潛在益處
- 若仍要探討，應先有嚴謹設計的前臨床或小型血流動力學研究，再考慮臨床試驗

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Nicardipine Hydrochloride In Sodium Chloride (nicardipine hydrochloride) prescribing information, WG Critical Care, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9ffe6b6f-b8bc-413f-9bec-7639e9d71d3d) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Nicardipine Hydrochloride In Sodium Chloride (nicardipine hydrochloride) prescribing information, WG Critical Care, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9ffe6b6f-b8bc-413f-9bec-7639e9d71d3d) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

