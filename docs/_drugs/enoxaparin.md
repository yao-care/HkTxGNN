---
layout: default
title: Enoxaparin
parent: 僅模型預測 (L5)
nav_order: 320
drugbank_id: DB01225
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Enoxaparin"
predicted_indications: ["thrombophilia due to protein C deficiency, autosomal recessive"]
description: "Enoxaparin：預測新適應症為體染色體隱性蛋白 C 缺乏所致血栓形成傾向 (thrombophilia due to protein C deficiency, autosomal recessive)（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Enoxaparin
{: .fs-9 }

證據等級: **L5** | 預測適應症: **1** 個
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

## Enoxaparin: 體染色體隱性蛋白 C 缺乏所致血栓形成傾向 (thrombophilia due to protein C deficiency, autosomal recessive)
{: .text-alpha }

## 一句話總結

Enoxaparin 是低分子量肝素，原本用於肺栓塞、瀰漫性血管內凝血 (DIC) 與猛爆性紫斑等凝血相關疾病。
TxGNN 模型預測它可能對**體染色體隱性蛋白 C 缺乏所致血栓形成傾向 (Thrombophilia due to protein C deficiency, autosomal recessive)** 有效，
但目前**沒有任何臨床試驗或文獻**直接支持，僅有模型預測與機轉推論。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 體染色體隱性蛋白 C 缺乏所致血栓形成傾向 (thrombophilia due to protein C deficiency, autosomal recessive) |
| TxGNN 預測分數 | 0.9958 |
| 證據等級 | L5（僅有模型預測，無實際研究；系統內部標註為 L4） |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Enoxaparin 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Enoxaparin是一種具有抗血栓特性的低分子量肝素。」英文原文："Enoxaparin is a low molecular weight heparin which has antithrombotic properties."（[DailyMed: Lovenox (enoxaparin sodium) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5017a927-2a24-4f27-89f9-27c805bf7d59)，版本日期 2026-05-28；查閱日期 2026-11-19）。根據一般藥理知識，Enoxaparin 是低分子量肝素，透過增強抗凝血酶 III 的活性，抑制第 Xa 因子（對凝血酶的抑制較弱），產生抗凝血作用。

蛋白 C 缺乏時，蛋白 C 抗凝血路徑（使第 Va、VIIIa 因子失活）失去作用，凝血酶生成不受控制，造成高凝血狀態。Enoxaparin 的抗凝血作用可以抵銷這種狀態。

原適應症中的猛爆性紫斑與後天性猛爆性紫斑，常由嚴重蛋白 C 缺乏引起，DIC 也屬於相近的凝血異常，這可能是 TxGNN 給出高分的原因。不過實務上，先天性蛋白 C 缺乏通常以蛋白 C 濃縮液和／或 warfarin 治療，肝素多作為急性期或銜接（bridging）用藥。Warfarin 可能暫時降低蛋白 C 而造成皮膚壞死，因此肝素銜接在臨床上是需要特別留意的環節。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

<!-- review:begin hk-lt-20261225-enoxaparin-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Enoxaparin 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00622648](https://clinicaltrials.gov/study/NCT00622648) | Study to Evaluate the Mortality Reduction of Enoxaparin in Hospitalized Acutely Ill Medical Receiving Enoxaparin | Phase 4 | Completed | 8329 | Sanofi-Aventis Administrative Office | 2008-01 – 2010-12 |
| [NCT00077792](https://clinicaltrials.gov/study/NCT00077792) | Enoxaparin and Thrombolysis Reperfusion for Acute Myocardial Infarction Treatment Thrombolysis in Myocardial Infarction - Study 25 (ExTRACT-TIMI25) | Phase 3 | Completed | 20506 | Sanofi-Aventis Administrative Office | 2002-10 – 2006-12 |
| [NCT00571649](https://clinicaltrials.gov/study/NCT00571649) | Venous Thromboembolic Event (VTE) Prophylaxis in Medically Ill Patients | Phase 3 | Completed | 8101 | Shatin | 2007-12 – 2010-11 |
| [NCT00457002](https://clinicaltrials.gov/study/NCT00457002) | Study of Apixaban for the Prevention of Thrombosis-related Events in Patients With Acute Medical Illness | Phase 3 | Completed | 6758 | Local Institution | 2007-06 – 2011-05 |
| [NCT00643201](https://clinicaltrials.gov/study/NCT00643201) | Efficacy and Safety Study of Apixaban for the Treatment of Deep Vein Thrombosis or Pulmonary Embolism | Phase 3 | Completed | 5614 | Local Institution | 2008-07 – 2013-03 |
| [NCT00439777](https://clinicaltrials.gov/study/NCT00439777) | Oral Direct Factor Xa Inhibitor Rivaroxaban in Patients With Acute Symptomatic Pulmonary Embolism - The EINSTEIN PE Study | Phase 3 | Completed | 4833 | Hong Kong · Wan Chai | 2007-03 – 2011-12 |
| [NCT00440193](https://clinicaltrials.gov/study/NCT00440193) | Oral Direct Factor Xa Inhibitor Rivaroxaban in Patients With Acute Symptomatic Deep Vein Thrombosis - The EINSTEIN DVT Study | Phase 3 | Completed | 3449 | Hong Kong · Wan Chai | 2007-03 – 2010-04 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 7 項，表中列出 7 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-enoxaparin-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-38403 | CLEXANE INJ 20MG/0.2ML | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |
| HK-38404 | CLEXANE INJ 40MG | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證皆由 Sanofi Hong Kong Limited 持有。

<!-- review:begin hk-lic-20261201s-enoxaparin-1 -->

> **查核更正（2026-12-01）**：原文為「兩張許可證皆由 Sanofi Hong Kong Limited 持有，狀態為有效。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-enoxaparin-1 -->

---

<!-- review:begin hk-lf-20261225-enoxaparin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Enoxaparin 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | enoxaparin sodium | 2 |
| 註冊證持有商 | SANOFI HONG KONG LIMITED | 2 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-enoxaparin-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（非仿單原文）：
  - 出血與凝血相關：血液疾病、血小板低下、肝素引起的血小板低下、凝血疾病、血友病、抗凝血酶 III 缺乏、Glanzmann 血小板無力症、血小板功能質性缺陷、顱內出血、腦內出血、胎盤早期剝離
  - 消化道與肝膽：肝衰竭、潰瘍性結腸炎、發炎性腸道疾病、活動性消化性潰瘍、膽道疾病、阻塞性黃疸
  - 眼部與心內膜：視網膜疾病、視網膜炎、糖尿病視網膜病變、糖尿病白內障、高血壓視網膜病變、感染性心內膜炎、心內膜炎、亞急性細菌性心內膜炎
  - 其他：骨質疏鬆、停經後骨質疏鬆、閉塞性動脈硬化
- **藥物交互作用**：共查得 100 筆，以下為部分範例。
  - 嚴重（Major）：Acetylsalicylic acid（阿斯匹靈）、Ibuprofen、Ketorolac、Abciximab、Alteplase、Acalabrutinib、Deferasirox、Trastuzumab emtansine、Ibritumomab tiuxetan、Tositumomab
  - 中度（Moderate）：Fenfluramine、Dexfenfluramine、Sibutramine、Aliskiren、Sugammadex、Iodide I-131 / I-123

其餘仿單警語與禁忌，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 目前沒有針對此適應症的臨床試驗或文獻，僅憑模型高分與機轉推論，證據不足以推進。
- 先天性蛋白 C 缺乏已有蛋白 C 濃縮液與 warfarin 等標準處置，Enoxaparin 較可能僅是急性期或銜接用途。此外，仿單層級的安全性資料尚未取得。

**若要推進需要：**
- 進行系統性文獻回顧，確認 Enoxaparin 在先天性蛋白 C 缺乏（含猛爆性紫斑）的使用經驗。
- 取得香港衛生署仿單的警語、禁忌與核准適應症內容。
- 補齊 Enoxaparin 的作用機轉資料（如從 DrugBank 取得）。
- 評估與現行標準治療（蛋白 C 濃縮液、warfarin）的定位與銜接方案。
- 針對出血風險與知識圖譜標示的禁忌族群，擬定安全性監測計畫。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Lovenox (enoxaparin sodium) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5017a927-2a24-4f27-89f9-27c805bf7d59) |
| 2026-12-01 | 「兩張許可證皆由 Sanofi Hong Kong Lim…」→「上表所列許可證皆由 Sanofi Hong Kong L…」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 7 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

