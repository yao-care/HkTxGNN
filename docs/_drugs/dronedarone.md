---
layout: default
title: Dronedarone
parent: 中證據等級 (L3-L4)
nav_order: 301
evidence_level: L4
indication_count: 9
last_modified_at: 2026-11-24
description: "Dronedarone：預測新適應症為中風 (stroke disorder)（證據等級 L4）。原適應症：心房顫動 (atrial fibrillation)"
monitor_inn: "DRONEDARONE"
predicted_indications: ["stroke disorder", "ABri amyloidosis", "cerebrovascular disorder", "brain stem infarction", "sick sinus syndrome 2, autosomal dominant", "duodenal obstruction", "cerebral artery occlusion", "sarcoglycanopathy", "Wildervanck syndrome"]
---

# Dronedarone
{: .fs-9 }

證據等級: **L4** | 預測適應症: **9** 個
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

## Dronedarone：從心房顫動到中風相關疾患
{: .text-alpha }

## 一句話總結

Dronedarone 是一種抗心律不整藥物，原本用於治療心房顫動 (atrial fibrillation)。
TxGNN 模型預測它可能對**中風 (stroke disorder)** 有效，
目前**無臨床試驗登記**，但有 **20 篇文獻**間接討論這個方向，且多數來自心房顫動族群的回溯或事後分析，並非直接的中風預防試驗。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 心房顫動 (atrial fibrillation) |
| 預測新適應症 | 中風 (stroke disorder) |
| TxGNN 預測分數 | 0.9997 |
| 證據等級 | L4（相關的腦血管疾患項目為 L3，皆為間接證據） |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold（列為研究問題，暫不推進） |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Dronedarone 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Dronedarone 的作用機轉尚不清楚。Dronedarone 具有屬於 Vaughan-Williams 全部四類的抗心律不整特性，但各項活性對臨床效果的貢獻尚不清楚。」英文原文："The mechanism of action of dronedarone is unknown. Dronedarone has antiarrhythmic properties belonging to all four Vaughan-Williams classes, but the contribution of each of these activities to the clinical effect is unknown."（[DailyMed: Multaq (dronedarone) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3bd4006a-8bad-4909-ac6d-b6d84390155c)，版本日期 2026-01-27；查閱日期 2026-11-19）。根據文獻摘要，dronedarone 是與 amiodarone 結構相似、但不含碘的苯并呋喃衍生物，具多通道阻斷特性（抑制鈉、鉀、鈣電流），屬於抗心律不整藥物。

心房顫動是心源性栓塞中風的主要原因。若 dronedarone 能維持竇性心律、降低心房顫動負擔，理論上可能間接降低中風風險。ATHENA 試驗的事後分析也提示中風風險下降。另有研究提出 dronedarone 可能具有獨立於抗心律不整作用之外的抗凝血與抗血小板效果，以及對心臟與腦部缺血／再灌流損傷的保護作用，但後者仍屬實驗室或前臨床層級。

不過，這些證據都來自心房顫動患者，而非原發性腦血管疾病族群，也沒有直接的中風預防試驗。PALLAS 試驗（永久性心房顫動）顯示 dronedarone 在高風險族群中有安全疑慮。因此，目前只能說「機轉上可能相關」，不能視為已證實的新適應症。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

以下依證據強度挑選最相關的文獻（針對「中風」與「腦血管疾患」兩項預測）。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [22082198](https://pubmed.ncbi.nlm.nih.gov/22082198/) | 2011 | RCT | N Engl J Med | 高風險永久性心房顫動患者使用 dronedarone，重大血管事件結果不佳，構成安全疑慮 |
| [22149318](https://pubmed.ncbi.nlm.nih.gov/22149318/) | 2011 | RCT 事後分析／統合分析 | Am J Cardiovasc Drugs | 針對陣發性或持續性心房顫動，整合隨機試驗評估 dronedarone 與中風發生率的關係 |
| [25820938](https://pubmed.ncbi.nlm.nih.gov/25820938/) | 2015 | 系統性回顧／統合分析 | Cochrane Database Syst Rev | 評估抗心律不整藥物於心臟電擊後維持竇性心律的效果 |
| [40387892](https://pubmed.ncbi.nlm.nih.gov/40387892/) | 2025 | RCT 事後分析 | Clin Res Cardiol | 在 EAST-AFNET 4 試驗中評估 amiodarone 與 dronedarone 早期節律控制的長期安全性與療效 |
| [37485722](https://pubmed.ncbi.nlm.nih.gov/37485722/) | 2023 | 世代研究 | Circ Arrhythm Electrophysiol | 比較 dronedarone 與 sotalol 在未使用過抗心律不整藥物的退伍軍人心房顫動患者中的效果與安全性 |
| [41152878](https://pubmed.ncbi.nlm.nih.gov/41152878/) | 2025 | 世代研究 | BMC Med | 探討 DOAC 與具交互作用的抗心律不整藥物併用，對中風與出血風險的影響 |
| [22433576](https://pubmed.ncbi.nlm.nih.gov/22433576/) | 2012 | 指引 | Can J Cardiol | 加拿大心血管學會心房顫動指引更新，涵蓋中風預防與節律／心率控制 |
| [20396635](https://pubmed.ncbi.nlm.nih.gov/20396635/) | 2010 | Review | Clin Interv Aging | 回顧 dronedarone 於心房顫動／心房撲動對降低中風的影響 |
| [20730068](https://pubmed.ncbi.nlm.nih.gov/20730068/) | 2010 | Review | Vasc Health Risk Manag | ATHENA 試驗降低全因死亡與心血管住院，事後分析提示中風風險下降 |
| [22366819](https://pubmed.ncbi.nlm.nih.gov/22366819/) | 2012 | 前臨床／回顧 | Cardiovasc Drugs Ther | 回顧 dronedarone 對心臟與腦部缺血／再灌流損傷的多效性保護作用 |

---

<!-- review:begin hk-lt-20261225-dronedarone-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Dronedarone 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00174785](https://clinicaltrials.gov/study/NCT00174785) | A Trial With Dronedarone to Prevent Hospitalization or Death in Patients With Atrial Fibrillation | Phase 3 | Completed | 4628 | Sanofi-Aventis Administrative Office | 2005-06 – 2008-03 |
| [NCT01151137](https://clinicaltrials.gov/study/NCT01151137) | Permanent Atrial fibriLLAtion Outcome Study Using Dronedarone on Top of Standard Therapy | Phase 3 | Terminated | 3236 | Sanofi-Aventis Administrative Office | 2010-07 – 2011-09 |
| [NCT06096337](https://clinicaltrials.gov/study/NCT06096337) | Pulsed Field Ablation (PFA) vs Anti-Arrhythmic Drug (AAD) Therapy as a First Line Treatment for Persistent Atrial Fibrillation | N/A | Active Not Recruiting | 484 | Queen Mary Hospital · Prince of Wales Hospital | 2023-12-28 – 2028-02-04 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 3 項，表中列出 3 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-dronedarone-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-59499 | MULTAQ TAB 400MG | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |

上表列出其中 1 張（共 2 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-dronedarone-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Dronedarone 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | dronedarone (as hydrochloride) | 2 |
| 註冊證持有商 | SANOFI HONG KONG LIMITED | 1 |
| 註冊證持有商 | JACOBSON MARKETING LIMITED | 1 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-dronedarone-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自知識圖譜的藥物－疾病禁忌關聯，並非仿單原文）：長 QT 症候群（含家族性）、尖端扭轉型心室頻脈 (torsades de pointes)、肝衰竭、缺鉀症、房室傳導阻滯、病竇症候群（含家族性）。
- **與本次預測相關的安全疑慮**：文獻指出 dronedarone 不適用於永久性心房顫動及失代償性心臟衰竭（PALLAS 試驗）。
- **藥物交互作用**：資料庫共收錄 100 筆交互作用，以下為部分列舉。
  - 嚴重 (Major)：Clarithromycin、Hydrocortisone、Amphotericin B（含各種劑型）、Loperamide、Dolasetron、Picosulfuric acid、Polyethylene glycol (3350 with electrolytes)
  - 中度 (Moderate)：Famotidine、Cimetidine、Aprepitant、Dexamethasone、Budesonide、Saxagliptin、Bisacodyl 等
- 此外，文獻提示與 DOAC 併用可能因藥動學交互作用升高 DOAC 濃度，需留意出血與中風風險。

其餘仿單警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- TxGNN 分數很高，但沒有任何臨床試驗，文獻也僅間接顯示心房顫動患者中風風險可能下降，且多為事後分析，未見直接的中風預防證據。
- dronedarone 在永久性心房顫動與失代償性心衰竭族群有明確安全疑慮，與中風高風險族群高度重疊，現階段不宜推進為新適應症。

**若要推進需要：**
- 取得 dronedarone 的作用機轉資料，釐清其降低中風風險是來自節律控制，還是獨立的抗凝血／抗血小板效果。
- 取得香港仿單的警語、禁忌與核准適應症全文。
- 設計以中風為主要終點的前瞻性研究，而非僅依賴 ATHENA 事後分析。
- 與 DOAC 等標準抗凝治療比較，並評估併用的交互作用與出血風險。
- 明確定義適用族群，排除永久性心房顫動與失代償性心衰竭患者。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Multaq (dronedarone) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3bd4006a-8bad-4909-ac6d-b6d84390155c) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 3 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

