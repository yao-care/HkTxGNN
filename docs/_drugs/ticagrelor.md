---
layout: default
title: Ticagrelor
parent: 僅模型預測 (L5)
nav_order: 876
evidence_level: L5
indication_count: 9
monitor_inn: "TICAGRELOR"
predicted_indications: ["intracranial arteriosclerosis", "Monckeberg arteriosclerosis", "priapism", "ischemic disease", "May-Thurner syndrome", "livedo reticularis", "vascular ectasia", "angiodysplasia", "venous thromboembolism"]
last_modified_at: 2026-11-24
description: "Ticagrelor：預測新適應症為顱內動脈硬化（證據等級 L5）。原適應症：香港許可證資料未載明核准適應症文字。知識圖譜記錄的關聯包括急性冠心症、周邊血管疾病、間歇性跛行、周邊動脈疾病"
---

# Ticagrelor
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

## Ticagrelor：從急性冠心症到顱內動脈硬化
{: .text-alpha }

## 一句話總結

Ticagrelor 是一種抗血小板藥物，知識圖譜記錄它與急性冠心症、周邊動脈疾病等血管疾病有關聯。
TxGNN 模型預測它可能對**顱內動脈硬化 (intracranial arteriosclerosis)** 有效。
目前有 **2 個直接相關的臨床試驗**和 **2 篇直接相關的文獻**，其中大型 Phase 3 試驗仍在進行、尚無結果。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證資料未載明核准適應症文字。知識圖譜記錄的關聯包括急性冠心症、周邊血管疾病、間歇性跛行、周邊動脈疾病（僅為知識圖譜關聯，非許可證核准內容） |
| 預測新適應症 | 顱內動脈硬化 |
| TxGNN 預測分數 | 0.9997 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 10 張／共 10 張） |
| 許可證數 | 10 張（有效 10 張） |
| 建議決策 | Proceed with Guardrails |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ticagrelor 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Ticagrelor 及其主要代謝物可與血小板 P2Y 12 ADP 受體可逆性交互作用，以阻止訊號傳導及血小板活化。Ticagrelor 與其活性代謝物的效價大致相當。」英文原文："Ticagrelor and its major metabolite reversibly interact with the platelet P2Y 12 ADP-receptor to prevent signal transduction and platelet activation. Ticagrelor and its active metabolite are approximately equipotent."（[DailyMed: Brilinta (ticagrelor) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f7b3f443-e83d-4bf2-0e96-023448fed9a8)，版本日期 2026-05-07；查閱日期 2026-11-19）。依一般藥理知識，Ticagrelor 是可逆性的 P2Y12 受體拮抗劑，能抑制 ADP 引起的血小板活化與聚集。它不是前驅藥，不需經 CYP2C19 活化，因此不受 CYP2C19 功能缺失基因型限制，而這個限制會降低 clopidogrel 的療效。

顱內動脈粥樣硬化狹窄造成缺血事件的機轉，包括富含血小板的血栓形成與動脈到動脈的栓塞。因此在機轉上，抑制 P2Y12 有生物學上的合理性。這與知識圖譜中記錄的心血管動脈疾病關聯，屬於同一類動脈粥樣硬化血栓問題。

要注意的是，顱內出血風險必須與潛在益處一併權衡。知識圖譜也記錄了顱內出血與此藥的禁忌關聯。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT05047172](https://clinicaltrials.gov/study/NCT05047172) (CAPTIVA) | Phase 3 | 進行中（不再招募） | 1683 | 比較 rivaroxaban、ticagrelor 或兩者併用是否優於 clopidogrel，主要終點為 1 年內缺血性中風、腦出血或血管性死亡。尚無結果 |
| [NCT06714526](https://clinicaltrials.gov/study/NCT06714526) | 無分期 | 招募中 | 100 | 症狀性顱內動脈粥樣硬化患者，比較基因型引導的 P2Y12 抑制劑選擇（含 ticagrelor）與標準 clopidogrel。規模小、尚無結果 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [39658130](https://pubmed.ncbi.nlm.nih.gov/39658130/) | 2025 | 世代研究 | Journal of NeuroInterventional Surgery | 顱內支架置放時，ticagrelor 60 mg 每日兩次加 aspirin 81 mg，與標準 aspirin 加 clopidogrel 方案比較的使用經驗 |
| [39862061](https://pubmed.ncbi.nlm.nih.gov/39862061/) | 2025 | 試驗設計與進度 | International Journal of Stroke | CAPTIVA 試驗的設計與早期進展，目的是找出優於 clopidogrel 加 aspirin 的雙重抗栓組合 |

<!-- review:begin hk-lt-20261225-ticagrelor-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Ticagrelor 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01994941](https://clinicaltrials.gov/study/NCT01994941) | Genotype Guided Versus Conventional Approach in Selection of Oral P2Y12 Receptor Blocker in Chinese Patients Suffering From Acute Coronary Syndrome | Phase 4 | Completed | 133 | Department of Medicine, the University of Hong Kong, Queen Mary Hospital, Hospital Authority | 2013-08 – 2015-08 |
| [NCT01991795](https://clinicaltrials.gov/study/NCT01991795) | A Study Comparing Cardiovascular Effects of Ticagrelor Versus Placebo in Patients With Type 2 Diabetes Mellitus | Phase 3 | Completed | 19271 | Research Site | 2014-02-10 – 2019-01-25 |
| [NCT00391872](https://clinicaltrials.gov/study/NCT00391872) | A Comparison of Ticagrelor (AZD6140) and Clopidogrel in Patients With Acute Coronary Syndrome | Phase 3 | Completed | 18624 | Research Site | 2006-10 – 2009-03 |
| [NCT01994720](https://clinicaltrials.gov/study/NCT01994720) | [SOCRATES -Acute Stroke Or Transient IsChaemic Attack TReated With Aspirin or Ticagrelor and Patient OutcomES] | Phase 3 | Completed | 13307 | Research Site | 2014-01-07 – 2016-03-02 |
| [NCT03354429](https://clinicaltrials.gov/study/NCT03354429) | THALES - Acute STroke or Transient IscHaemic Attack Treated With TicAgreLor and ASA for PrEvention of Stroke and Death | Phase 3 | Completed | 11016 | Research Site | 2018-01-22 – 2019-12-13 |
| [NCT02164864](https://clinicaltrials.gov/study/NCT02164864) | Evaluation of Dual Therapy With Dabigatran vs. Triple Therapy With Warfarin in Patients With AF That Undergo a PCI With Stenting (REDUAL-PCI) | Phase 3 | Completed | 2725 | Prince of Wales Hosp, Dept of Med & Therapeutics · Princess Margaret Hospital · Queen Elizabeth Hospital，另有 1 間 | 2014-07-22 – 2017-06-05 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 6 項，表中列出 6 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-ticagrelor-1 -->

## 香港上市資訊

香港含本藥成分的許可證皆為單一成分（張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表），以下列出 5 張主要許可證。資料中未提供劑型與核准適應症文字。

<!-- review:begin hk-lic-20261117-ticagrelor-1 -->

> **查核更正（2026-12-01）**：原文為「香港共有 8 張有效的單一成分許可證」。已更正：衞生署藥物辦公室註冊藥劑製品名單（2026-11-13 版）另有 HK-69168、HK-69169 屬於本藥的現行註冊（2026-03 版名單之後新增），原本沒有收進本頁資料（2026-11-17 核對）。 2026-12-01 更新：拿掉寫死的許可證張數與狀態字樣，最新情況見本頁快速總覽與許可證表。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261117-ticagrelor-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-61187 | BRILINTA TAB 90MG | 單一成分 | ASTRAZENECA HONG KONG LIMITED | 有效 |
| HK-64706 | BRILINTA TABLETS 60MG | 單一成分 | ASTRAZENECA HONG KONG LIMITED | 有效 |
| HK-67990 | TICAGRELOR SANDOZ TABLETS 90MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-68970 | SYNLINTA FILM-COATED TABLETS 90MG | 單一成分 | SYNCO (H.K.) LIMITED | 有效 |
| HK-68747 | TRILINTA TABLETS 90MG | 單一成分 | SB PHARMA LIMITED | 有效 |

上表列出其中 5 張（共 10 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-ticagrelor-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Ticagrelor 在資料中有 10 項註冊，其中 10 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | ticagrelor | 10 |
| 註冊證持有商 | ASTRAZENECA HONG KONG LIMITED | 2 |
| 註冊證持有商 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITED | 2 |
| 註冊證持有商 | SYNCO (H.K.) LIMITED | 1 |
| 註冊證持有商 | SANDOZ HONG KONG LIMITED | 1 |
| 註冊證持有商 | SB PHARMA LIMITED | 1 |
| 註冊證持有商 | 其餘 3 項 | 3 |
| 製劑類別 | 單一成分 | 10 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 10 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-ticagrelor-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（非仿單文字）：肝衰竭、肝病、膽囊疾病、顱內出血。
- **藥物交互作用**：共查得 100 筆交互作用記錄。
  - 嚴重（Major）：Clarithromycin。
  - 中度（Moderate）：Acetylsalicylic acid（aspirin）、Morphine、Simvastatin、Dexamethasone、Budesonide、Aprepitant、Saxagliptin 等。

其餘警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 有兩個直接研究顱內動脈硬化的試驗，其中 CAPTIVA 為大型 Phase 3，另有一篇顱內支架的世代研究。但目前沒有已完成的隨機試驗結果，因此證據等級為 L3，而非更高。
- 機轉上合理，但顱內出血風險是主要顧慮，須嚴格控管。

**若要推進需要：**
- 等待 CAPTIVA 試驗結果（預計 2027 年 1 月完成），確認 ticagrelor 相對於 clopidogrel 的療效與出血風險。
- 取得香港仿單的警語、禁忌與核准適應症文字，並補齊作用機轉資料。
- 制定病人篩選標準（排除顱內出血風險高者）、抗血小板療程長度與出血監測計畫。
- 評估與 clarithromycin 等強效 CYP3A 抑制劑及 aspirin 的交互作用管理。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「香港共有 8 張有效的單一成分許可證」→「香港含本藥成分的許可證皆為單一成分（張數與有效張數見本頁快速」 | 更正（2026-12-01 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Brilinta (ticagrelor) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f7b3f443-e83d-4bf2-0e96-023448fed9a8) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 10 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 6 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

