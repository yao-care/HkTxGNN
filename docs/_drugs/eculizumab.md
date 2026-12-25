---
layout: default
title: Eculizumab
parent: 僅模型預測 (L5)
nav_order: 307
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "ECULIZUMAB"
predicted_indications: ["cyclic hematopoiesis", "autosomal recessive severe congenital neutropenia due to JAGN1 deficiency", "X-linked severe congenital neutropenia", "congenital neutropenia-myelofibrosis-nephromegaly syndrome", "adult idiopathic neutropenia", "autosomal recessive severe congenital neutropenia due to CXCR2 deficiency", "primary immunodeficiency syndrome due to p14 deficiency", "autosomal recessive severe congenital neutropenia due to CSF3R deficiency", "severe congenital neutropenia", "primary release disorder of platelets"]
description: "Eculizumab：預測新適應症為週期性造血異常 (cyclic hematopoiesis)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Eculizumab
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

## Eculizumab: 週期性造血異常 (cyclic hematopoiesis)
{: .text-alpha }

## 一句話總結

Eculizumab 是一種 C5 補體抑制劑，原本用於陣發性夜間血色素尿症（PNH）與視神經脊髓炎（NMO）。
TxGNN 模型預測它可能對**週期性造血異常 (Cyclic Hematopoiesis)** 有效，但目前**沒有任何臨床試驗與直接文獻**支持，屬於純模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 週期性造血異常 (cyclic hematopoiesis) |
| TxGNN 預測分數 | 0.9997 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Eculizumab 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Eculizumab為SOLIRIS的活性成分，是一種單株抗體，能以高親和力專一性結合補體蛋白C5，從而抑制其裂解為C5a及C5b，並阻止末端補體複合物C5b-9的生成。SOLIRIS可抑制PNH患者中末端補體介導的血管內溶血，以及aHUS患者中補體介導的血栓性微血管病變（TMA）。」英文原文："Eculizumab, the active ingredient in SOLIRIS, is a monoclonal antibody that specifically binds to the complement protein C5 with high affinity, thereby inhibiting its cleavage to C5a and C5b and preventing the generation of the terminal complement complex C5b-9. SOLIRIS inhibits terminal complement-mediated intravascular hemolysis in PNH patients and complement-mediated thrombotic microangiopathy (TMA) in patients with aHUS."（[DailyMed: Soliris (eculizumab) prescribing information, Alexion Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ebcd67fa-b4d1-4a22-b33d-ee8bf6b9c722)，版本日期 2026-07-08；查閱日期 2026-11-19）。根據已知資訊，Eculizumab 是一種針對補體 C5 的單株抗體，可抑制末端補體路徑，在 PNH 等補體驅動的疾病中療效已被證實。

然而，週期性造血異常（週期性嗜中性球低下症）主要由 *ELANE* 基因突變引起，目前沒有已確立的補體介導機轉。因此，0.9997 的高分來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，並非生物學證據，也未獲得機轉或臨床證據支持。

預測名單中的其他疾病（如各型先天性嗜中性球低下症、成人特發性嗜中性球低下症等）也有同樣情形：病因與顆粒球生成、趨化或 G-CSF 訊號有關，與 C5 抑制缺乏明確關聯。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無針對週期性造血異常的相關文獻。

（預測排名第 4 的「先天性嗜中性球低下症-骨髓纖維化-腎腫大症候群」雖檢索到 20 篇文獻，但內容多為 PNH、血栓性微血管病變/aHUS、重症肌無力與 CD59 缺乏，反映的是 Eculizumab 已知的適應症，並非針對該疾病，故不納入作為支持證據。）

---

<!-- review:begin hk-lt-20261225-eculizumab-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Eculizumab 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT04432584](https://clinicaltrials.gov/study/NCT04432584) | A Study Evaluating the Safety, Pharmacokinetics, and Efficacy of Crovalimab Versus Eculizumab in Participants With Paroxysmal Nocturnal Hemoglobinuria… | Phase 3 | Active Not Recruiting | 190 | Prince of Wales Hospital | 2020-09-30 – 2027-04-18 |
| [NCT01892345](https://clinicaltrials.gov/study/NCT01892345) | A Randomized Controlled Trial of Eculizumab in AQP4 Antibody-positive Participants With NMO (PREVENT Study) | Phase 3 | Terminated | 143 | Prince of Wales Hospital | 2014-04-11 – 2018-07-17 |
| [NCT02003144](https://clinicaltrials.gov/study/NCT02003144) | An Open Label Extension Trial of Eculizumab in Relapsing NMO Patients | Phase 3 | Completed | 119 | Prince of Wales Hospital | 2015-01-12 – 2021-07-12 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 3 項，表中列出 3 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-eculizumab-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-61188 | SOLIRIS CONCENTRATE FOR SOLUTION FOR INFUSION 300MG/30ML | 單一成分 | ASTRAZENECA HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-eculizumab-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Eculizumab 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | eculizumab | 1 |
| 註冊證持有商 | ASTRAZENECA HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-eculizumab-1 -->

## 安全性考量

- **藥物交互作用**：共查得 4 筆，皆為輕微（Minor）等級，涉及人類免疫球蛋白 G（靜脈、皮下、肌肉注射，及靜脈併皮下製劑）。
- **感染風險**：C5 阻斷會增加感染風險（特別是腦膜炎雙球菌）。若用於免疫缺陷或嗜中性球低下族群，此風險需特別審慎評估。

其他警語與禁忌症資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測純為模型推論（L5），沒有臨床試驗或直接文獻，且缺乏合理的補體相關機轉。
- 目標族群本身有嚴重感染風險，C5 阻斷可能使風險更高。

**若要推進需要：**
- 補充 Eculizumab 的作用機轉資料，並釐清週期性造血異常是否有任何補體參與的證據。
- 取得香港仿單的警語與禁忌症資料，完成安全性篩選。
- 先進行前臨床或機轉研究，確認有生物學依據後，再考慮臨床試驗設計。
- 評估與現行標準治療（G-CSF、造血幹細胞移植）相比的潛在價值。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Soliris (eculizumab) prescribing information, Alexion Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ebcd67fa-b4d1-4a22-b33d-ee8bf6b9c722) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 3 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

