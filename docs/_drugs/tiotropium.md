---
layout: default
title: Tiotropium
parent: 僅模型預測 (L5)
nav_order: 881
evidence_level: L5
indication_count: 4
monitor_inn: "TIOTROPIUM"
predicted_indications: ["respiratory malformation", "Rienhoff syndrome", "hyperlucent lung", "tracheal stenosis"]
last_modified_at: 2026-11-24
description: "Tiotropium：預測新適應症為呼吸道畸形 (respiratory malformation)（證據等級 L5）。香港藥劑製品註冊：4 張（有效 4 張）"
---

# Tiotropium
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

## Tiotropium: 呼吸道畸形 (respiratory malformation)
{: .text-alpha }

## 一句話總結

Tiotropium 是一種長效抗膽鹼吸入型支氣管擴張劑，已在香港上市。
TxGNN 模型預測它可能對**呼吸道畸形 (respiratory malformation)** 有效。
目前沒有直接以此疾病為對象的研究，只有 3 個囊狀纖維化 (cystic fibrosis) 試驗和 5 篇間接文獻，因此證據仍屬模型預測階段。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 呼吸道畸形 (respiratory malformation) |
| TxGNN 預測分數 | 0.9995 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效 4 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Tiotropium 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Tiotropium 是一種長效抗蕈毒鹼劑，常被稱為抗膽鹼劑。其對蕈毒鹼受體各亞型 M 1 至 M 5 具有相似的親和力。在呼吸道中，其藉由抑制平滑肌上的 M 3 受體而產生藥理作用，導致支氣管擴張。」英文原文："Tiotropium is a long-acting, antimuscarinic agent, which is often referred to as an anticholinergic. It has similar affinity to the subtypes of muscarinic receptors, M 1 to M 5. In the airways, it exhibits pharmacological effects through inhibition of M 3 -receptors at the smooth muscle leading to bronchodilation."（[DailyMed: Spiriva Handihaler (tiotropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=820839ef-e53d-47e8-a3b9-d911ff92e6a9)，版本日期 2025-11-10；查閱日期 2026-11-19）。從試驗描述可知，tiotropium 屬於長效抗膽鹼藥物，透過吸入裝置（如 Respimat）給藥，主要作用是舒張支氣管。

結構性的呼吸道畸形無法靠藥物矯正。Tiotropium 最多可能改善畸形所伴隨的繼發性氣流阻塞症狀，兩者之間沒有已建立的直接機轉連結。

已配對到的試驗全部以囊狀纖維化患者為對象，並非畸形族群，應是經由疾病本體對應才與此預測相連。文獻也屬間接證據，內容包括雙重支氣管擴張劑的綜述、一例漏斗胸合併 COVID-19 的個案、纖毛運動研究和運動生理學研究。因此，高分更像是模型的計算結果，臨床上尚無支持。

## 臨床試驗證據

以下試驗均以囊狀纖維化患者為對象，並非呼吸道畸形患者，只能視為 tiotropium 在慢性氣道疾病族群的間接安全性與療效參考。

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT01179347](https://clinicaltrials.gov/study/NCT01179347) | Phase 3 | 完成 | 464 | 雙盲、安慰劑對照，評估 Respimat 給藥 tiotropium 5 mcg 每日一次、12 週，用於囊狀纖維化的療效與安全性 |
| [NCT00737100](https://clinicaltrials.gov/study/NCT00737100) | Phase 2 | 完成 | 510 | 比較 2.5 mcg 與 5 mcg 兩種劑量對囊狀纖維化患者肺功能的影響，以選出最佳劑量 |
| [NCT02172534](https://clinicaltrials.gov/study/NCT02172534) | Phase 1 | 完成 | 113 | 評估兒童與青少年／成人囊狀纖維化患者單次及多次給藥（28 天）的安全性、耐受性與藥物動力學 |

## 文獻證據

這些文獻均未直接研究呼吸道畸形。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [31522031](https://pubmed.ncbi.nlm.nih.gov/31522031/) | 2019 | RCT | Respiratory Medicine | 探討 tiotropium/olodaterol 使肺過度充氣減輕後，對 COPD 患者運動時心循環反應的影響 |
| [26229457](https://pubmed.ncbi.nlm.nih.gov/26229457/) | 2015 | Review | Int J Chron Obstruct Pulmon Dis | 回顧 indacaterol/glycopyrronium 雙重支氣管擴張劑對 COPD 患者症狀與生活品質的影響 |
| [22608352](https://pubmed.ncbi.nlm.nih.gov/22608352/) | 2012 | Cohort | Respiratory Medicine | COPD 患者鼻腔纖毛擺動頻率降低 |
| [40850565](https://pubmed.ncbi.nlm.nih.gov/40850565/) | 2025 | 前臨床／機轉研究 | Chemico-Biological Interactions | 小鼠接觸有機磷神經毒劑後，膽鹼訊號失調導致呼吸功能障礙的機轉 |
| [33787023](https://pubmed.ncbi.nlm.nih.gov/33787023/) | 2021 | 個案報告 | Rev Fac Cienc Med (Córdoba) | 漏斗胸年輕患者感染 COVID-19，肺功能改變可能使病情加重 |

<!-- review:begin hk-lt-20261225-tiotropium-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Tiotropium 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01397890](https://clinicaltrials.gov/study/NCT01397890) | Efficacy and Tolerability of Symbicort as an add-on Treatment to Spiriva Compare With Spiriva Alone in Patients With Severe Chronic Obstructive Pulmon… | Phase 4 | Completed | 793 | Research Site | 2011-07 – 2013-06 |
| [NCT02296138](https://clinicaltrials.gov/study/NCT02296138) | Comparing the Efficacy of Tiotropium + Olodaterol (5/5 µg) Fixed Dose Combination (FDC) Over Tiotropium 5µg in Reducing Moderate to Severe Exacerbatio… | Phase 3 | Completed | 7903 | 1237.19.85201 Boehringer Ingelheim Investigational Site · 1237.19.85202 Boehringer Ingelheim Investigational Site · 1237.19.85203 Boehringer Ingelheim Investigational Site | 2015-01-13 – 2017-03-29 |
| [NCT00144339](https://clinicaltrials.gov/study/NCT00144339) | Evaluation of the Long- Term Effects of Spiriva on Lung Function in COPD Patients | Phase 3 | Completed | 5993 | 205.235.1401 Boehringer Ingelheim Investigational Site · 205.235.1403 Boehringer Ingelheim Investigational Site · 205.235.1402 Boehringer Ingelheim Investigational Site，另有 1 間 | 2002-12 |
| [NCT00387088](https://clinicaltrials.gov/study/NCT00387088) | Tiotropium / Respimat One Year Study in COPD. | Phase 3 | Completed | 3991 | 205.372.85203 Boehringer Ingelheim Investigational Site · 205.372.85201 Boehringer Ingelheim Investigational Site | 2006-09 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 4 項，表中列出 4 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-tiotropium-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-51091 | SPIRIVA CAP FOR INHALATION 18MCG | 單一成分 | BOEHRINGER INGELHEIM (HK) LTD | 有效 |
| HK-57639 | SPIRIVA RESPIMAT SOL FOR INHAL 2.5MCG | 單一成分 | BOEHRINGER INGELHEIM (HK) LTD | 有效 |
| HK-50663 | SPIRIVA CAP FOR INHAL 18MCG (COMBOPACK) | 單一成分 | BOEHRINGER INGELHEIM (HK) LTD | 有效 |
| HK-64356 | SPIOLTO RESPIMAT INHALATION SOLUTION 2.5MCG/2.5MCG | 複方 | BOEHRINGER INGELHEIM (HK) LTD | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lic-20261201s-tiotropium-1 -->

> **查核更正（2026-12-01）**：原文為「目前 4 張許可證皆為有效狀態。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-tiotropium-1 -->

<!-- review:begin hk-lf-20261225-tiotropium-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Tiotropium 在資料中有 4 項註冊，其中 4 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | tiotropium (as bromide) | 3 |
| 有效成分組合（註冊名單原文） | olodaterol (as hydrochloride); tiotropium (as bromide) | 1 |
| 註冊證持有商 | BOEHRINGER INGELHEIM (HK) LTD | 4 |
| 製劑類別 | 單一成分 | 3 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 4 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-tiotropium-1 -->

## 安全性考量

- **藥物交互作用**：已完成交互作用查詢，共 100 筆記錄。主要是與其他抗膽鹼藥物併用時，抗膽鹼作用可能疊加，列為中度交互作用的有：
  - Hyoscyamine
  - Atropine
  - Glycopyrronium
  - Clidinium
  - Dicyclomine
  - Trospium
  - Scopolamine
  - Propantheline
  - Methscopolamine
  - Mepenzolate
- 其他中度交互作用藥物還有 Eluxadoline、Prucalopride 和吸入型人類胰島素。
- Cimetidine 為輕度交互作用。

警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何試驗或文獻直接研究呼吸道畸形，現有證據僅為囊狀纖維化試驗與間接文獻。
- 結構性畸形無法靠支氣管擴張劑矯正，機轉上的連結薄弱，因此證據等級為 L5。

**若要推進需要：**
- 取得 tiotropium 詳細的作用機轉資料，釐清其與呼吸道畸形的可能關聯。
- 找出呼吸道畸形患者的臨床資料，例如病例系列或觀察性研究，確認是否有伴隨的氣流阻塞症狀可作為治療目標。
- 取得香港原廠仿單的警語與禁忌症，完成安全性評估。
- 若有初步訊號，再設計針對畸形族群的小型探索性研究。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Spiriva Handihaler (tiotropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=820839ef-e53d-47e8-a3b9-d911ff92e6a9) |
| 2026-12-01 | 「目前 4 張皆有效」→ 刪除 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 4 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 4 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

