---
layout: default
title: Apixaban
parent: 僅模型預測 (L5)
nav_order: 67
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Apixaban"
predicted_indications: ["migraine disorder"]
description: "Apixaban：預測新適應症為偏頭痛 (migraine disorder)（證據等級 L5）。香港藥劑製品註冊：12 張（有效 12 張）"
---

# Apixaban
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

## Apixaban: 偏頭痛 (migraine disorder)
{: .text-alpha }

## 一句話總結

Apixaban 是一種口服第 Xa 因子抑制劑類抗凝血藥物。
TxGNN 模型預測它可能對**偏頭痛 (migraine disorder)** 有效，但目前**沒有任何研究支持**此方向：僅有 1 個間接相關的臨床試驗，以及 3 篇文獻，其中與 apixaban 直接相關的個案報告顯示偏頭痛惡化或未改善。證據等級為 **L5**。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 偏頭痛 (migraine disorder) |
| TxGNN 預測分數 | 0.9902 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 12 張／共 12 張） |
| 許可證數 | 12 張（有效 12 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Apixaban 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Apixaban為一種FXa選擇性抑制劑。其抗血栓活性不需要抗凝血酶III。Apixaban可抑制游離型及血塊結合型FXa，以及凝血酶原酶活性。Apixaban對血小板凝集無直接作用，但可間接抑制由凝血酶誘發的血小板凝集。」英文原文："Apixaban is a selective inhibitor of FXa. It does not require antithrombin III for antithrombotic activity. Apixaban inhibits free and clot-bound FXa, and prothrombinase activity. Apixaban has no direct effect on platelet aggregation, but indirectly inhibits platelet aggregation induced by thrombin."（[DailyMed: Eliquis (apixaban) prescribing information, Aphena Pharma Solutions - Tennessee, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41a133ef-e461-48ad-8221-b735bdd0ec25)，版本日期 2026-09-24；查閱日期 2026-11-19）。Apixaban 屬於直接口服抗凝血藥（第 Xa 因子抑制劑），理論上可減少血栓形成。

文獻中提出的假說包括：微小血栓，或經由卵圓孔未閉 (PFO) 的反常性栓塞，可能與有預兆偏頭痛有關；另有回溯性研究顯示，抗磷脂抗體陽性的難治型偏頭痛患者，使用抗栓治療後可能有所改善。不過該研究並未明確以 apixaban 為受試藥物。

這些機轉推論都屬推測。與 apixaban 直接相關的兩篇個案報告方向不利：一例在開始 apixaban 後有預兆偏頭痛惡化，另一例在 warfarin 下緩解、換成 apixaban 後復發。這反而不支持 DOAC 類藥物對偏頭痛具有益處。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00562289](https://clinicaltrials.gov/study/NCT00562289) | Phase 3 | 完成 | 664 | 比較 PFO 封堵、抗凝血藥與抗血小板治療對預防中風復發的效果；偏頭痛並非主要終點，也非 apixaban 專屬試驗，僅提供間接背景 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [33402037](https://pubmed.ncbi.nlm.nih.gov/33402037/) | 2021 | 回溯性研究 | Lupus | 75 位難治型偏頭痛且抗磷脂抗體陽性的患者接受抗栓治療，探討症狀反應；apixaban 並非明確的受試藥物 |
| [37582651](https://pubmed.ncbi.nlm.nih.gov/37582651/) | 2023 | 個案報告＋文獻回顧 | The Neurologist | 有預兆偏頭痛在開始 apixaban 後惡化；現有文獻稀少且結論不一 |
| [28960288](https://pubmed.ncbi.nlm.nih.gov/28960288/) | 2017 | 個案報告 | Headache | 一位患者在 warfarin 下偏頭痛緩解，改用 apixaban 後 3 週內復發，恢復 warfarin 後再度緩解 |

<!-- review:begin hk-lt-20261225-apixaban-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Apixaban 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00412984](https://clinicaltrials.gov/study/NCT00412984) | Apixaban for the Prevention of Stroke in Subjects With Atrial Fibrillation | Phase 3 | Completed | 20976 | Local Institution | 2006-12-31 – 2011-05-25 |
| [NCT00457002](https://clinicaltrials.gov/study/NCT00457002) | Study of Apixaban for the Prevention of Thrombosis-related Events in Patients With Acute Medical Illness | Phase 3 | Completed | 6758 | Local Institution | 2007-06 – 2011-05 |
| [NCT00496769](https://clinicaltrials.gov/study/NCT00496769) | A Phase III Study of Apixaban in Patients With Atrial Fibrillation | Phase 3 | Completed | 6421 | Local Institution | 2007-08-31 – 2017-05-25 |
| [NCT00643201](https://clinicaltrials.gov/study/NCT00643201) | Efficacy and Safety Study of Apixaban for the Treatment of Deep Vein Thrombosis or Pulmonary Embolism | Phase 3 | Completed | 5614 | Local Institution | 2008-07 – 2013-03 |
| [NCT00633893](https://clinicaltrials.gov/study/NCT00633893) | Efficacy and Safety Study of Apixaban for Extended Treatment of Deep Vein Thrombosis or Pulmonary Embolism | Phase 3 | Completed | 2711 | Local Institution | 2008-05 – 2012-08 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 5 項，表中列出 5 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-apixaban-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-61377 | ELIQUIS TAB 2.5MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-62094 | ELIQUIS TAB 5MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-67692 | APIXABAN SANDOZ TABLETS 2.5MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-67693 | APIXABAN SANDOZ TABLETS 5MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-68762 | APIXABAN TEVA TABLETS 2.5MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |

上表列出其中 5 張（共 12 張）。

<!-- licenses:end -->

本藥在香港有含本藥成分的有效許可證（張數見本頁快速總覽與「香港上市資訊」的許可證表），均為單一成分製劑，此處僅列出 5 張。

<!-- review:begin hk-lic-20261117-apixaban-1 -->

> **查核更正（2026-11-24）**：原文為「本藥在香港共有 10 張有效許可證」。已更正：衞生署藥物辦公室註冊藥劑製品名單（2026-11-13 版）另有 HK-69237、HK-69238 屬於本藥的現行註冊（2026-03 版名單之後新增），原本沒有收進本頁資料（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261117-apixaban-1 -->

<!-- review:begin hk-lf-20261225-apixaban-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Apixaban 在資料中有 12 項註冊，其中 12 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | apixaban | 12 |
| 註冊證持有商 | I & C (HONG KONG) LIMITED | 2 |
| 註冊證持有商 | HIND WING CO LTD | 2 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 2 |
| 註冊證持有商 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITED | 2 |
| 註冊證持有商 | SANDOZ HONG KONG LIMITED | 2 |
| 註冊證持有商 | 其餘 1 項 | 2 |
| 製劑類別 | 單一成分 | 12 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 12 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-apixaban-1 -->

## 安全性考量

- **藥物交互作用**：已查詢到 100 筆交互作用紀錄，以下列出部分主要項目：
  - 嚴重 (Major)：乙醯水楊酸（阿斯匹靈）、Cobicistat、Deferasirox、Ibritumomab tiuxetan、Tositumomab
  - 中度 (Moderate)：Aprepitant、Clarithromycin、Clotrimazole、Dexamethasone、Miconazole 等

其他安全性資訊（警語、禁忌症）請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何研究支持 apixaban 用於偏頭痛，唯一的 Phase 3 試驗並非偏頭痛試驗，且 apixaban 直接相關的個案報告顯示偏頭痛惡化或未改善，故證據等級為 L5。
- TxGNN 分數雖高，但缺乏實證與合理的機轉支持，且現有訊號偏向不利，不建議推進。

**若要推進需要：**
- 取得 apixaban 作用機轉的詳細資料，並釐清與偏頭痛的可能關聯
- 針對偏頭痛（特別是有預兆偏頭痛或合併 PFO、抗磷脂抗體者）設計直接評估 apixaban 的對照研究
- 取得香港仿單的警語與禁忌症資訊，完成安全性篩選
- 評估偏頭痛患者使用抗凝血藥的出血風險與獲益比

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「本藥在香港共有 10 張有效許可證」→「本藥在香港有含本藥成分的有效許可證（張數見本頁快速總覽與「香」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Eliquis (apixaban) prescribing information, Aphena Pharma Solutions - Tennessee, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41a133ef-e461-48ad-8221-b735bdd0ec25) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 12 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 5 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

