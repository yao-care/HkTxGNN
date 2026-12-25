---
layout: default
title: Dabigatran Etexilate
parent: 僅模型預測 (L5)
nav_order: 241
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Dabigatran Etexilate：預測新適應症為硬化性膽管炎 (Sclerosing Cholangitis)（證據等級 L5）。原適應症：香港許可證資料未載明核准適應症"
monitor_inn: "DABIGATRAN ETEXILATE"
predicted_indications: ["sclerosing cholangitis", "obsolete familial combined hyperlipidemia", "hypoalphalipoproteinemia", "homozygous familial hypercholesterolemia", "primary release disorder of platelets"]
---

# Dabigatran Etexilate
{: .fs-9 }

證據等級: **L5** | 預測適應症: **5** 個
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

## Dabigatran Etexilate：從（原適應症未登載）到硬化性膽管炎
{: .text-alpha }

## 一句話總結

Dabigatran etexilate 是口服直接凝血酶抑制劑（抗凝血劑），香港已有多張許可證上市。
TxGNN 模型預測它可能對**硬化性膽管炎 (Sclerosing Cholangitis)** 有效，但目前**沒有任何臨床試驗**，僅有 **1 篇間接相關文獻**（為其他藥物的交互作用研究），證據僅停留在模型預測層級。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證資料未載明核准適應症 |
| 預測新適應症 | 硬化性膽管炎 (Sclerosing Cholangitis) |
| TxGNN 預測分數 | 0.9982 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 6 張／共 6 張） |
| 許可證數 | 6 張（有效 6 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Dabigatran Etexilate 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Dabigatran及其醯基葡萄糖醛酸苷為競爭性直接凝血酶抑制劑。由於凝血酶（絲胺酸蛋白酶）在凝血級聯反應中可使纖維蛋白原轉化為纖維蛋白，因此抑制凝血酶可防止血栓形成。」英文原文："Dabigatran and its acyl glucuronides are competitive, direct thrombin inhibitors. Because thrombin (serine protease) enables the conversion of fibrinogen into fibrin during the coagulation cascade, its inhibition prevents the development of a thrombus."（[DailyMed: Dabigatran (dabigatran etexilate) prescribing information, AvPAK](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39ac558a-b375-f3c1-e063-6394a90aa901)，版本日期 2026-11-02；查閱日期 2026-11-19）。根據已知資訊，dabigatran 是直接凝血酶（thrombin）抑制劑，屬於口服抗凝血劑。

從機轉推測，凝血酶／PAR-1 訊號與肝臟纖維化及發炎有關，理論上可能與膽管病變的纖維化過程有所關聯。不過這只是推論，目前沒有直接證據支持。

TxGNN 的高分（0.9982）僅是計算預測。唯一連結的文獻是另一個藥物（cilofexor）的藥物交互作用評估，並非 dabigatran 在硬化性膽管炎的療效研究。

其他排名較前的預測（家族性複合型高脂血症、低 α 脂蛋白血症、同合子家族性高膽固醇血症、血小板原發性釋放障礙）在機轉上的連結更弱，且部分疾病術語已過時；其分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [36906733](https://pubmed.ncbi.nlm.nih.gov/36906733/) | 2023 | 其他（藥物交互作用／藥理評估） | Clinical Pharmacokinetics | 評估 FXR 促效劑 cilofexor（開發用於 NASH 與原發性硬化性膽管炎）的 CYP450 與轉運蛋白交互作用；並非 dabigatran 的療效研究，僅屬間接相關 |

---

<!-- review:begin hk-lt-20261225-dabigatran_etexilate-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Dabigatran Etexilate 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT04045093](https://clinicaltrials.gov/study/NCT04045093) | Dabigatran for Mitral Stenosis Atrial Fibrillation | Phase 4 | Suspended | 370 | The University of Hong Kong / Queen Mary Hospital | 2020-10-22 – 2027-09-30 |
| [NCT00262600](https://clinicaltrials.gov/study/NCT00262600) | Randomized Evaluation of Long Term Anticoagulant Therapy (RE-LY) With Dabigatran Etexilate | Phase 3 | Completed | 18113 | 1160.26.1001 Boehringer Ingelheim Investigational Site · 1160.26.1002 Boehringer Ingelheim Investigational Site · 1160.26.1003 Boehringer Ingelheim Investigational Site，另有 1 間 | 2005-12 |
| [NCT00808067](https://clinicaltrials.gov/study/NCT00808067) | RELY-ABLE Long Term Multi-center Extension of Dabigatran Treatment in Patients With Atrial Fibrillation Who Completed RE-LY Trial | Phase 3 | Completed | 5897 | 1160.71.1003 Boehringer Ingelheim Investigational Site · 1160.71.1004 Boehringer Ingelheim Investigational Site | 2008-11 – 2012-12 |
| [NCT02239120](https://clinicaltrials.gov/study/NCT02239120) | Dabigatran Etexilate for Secondary Stroke Prevention in Patients With Embolic Stroke of Undetermined Source (RE-SPECT ESUS) | Phase 3 | Completed | 5390 | Prince of Wales Hospital · Pamela Youde Nethersole Eastern Hospital · Queen Mary Hospital | 2014-11-27 – 2018-08-14 |
| [NCT02164864](https://clinicaltrials.gov/study/NCT02164864) | Evaluation of Dual Therapy With Dabigatran vs. Triple Therapy With Warfarin in Patients With AF That Undergo a PCI With Stenting (REDUAL-PCI) | Phase 3 | Completed | 2725 | Prince of Wales Hosp, Dept of Med & Therapeutics · Princess Margaret Hospital · Queen Elizabeth Hospital，另有 1 間 | 2014-07-22 – 2017-06-05 |
| [NCT03240120](https://clinicaltrials.gov/study/NCT03240120) | A Study of Dabigatran Etexilate as Primary Treatment of Malignancy Associated Venous Thromboembolism | Phase 3 | Unknown | 99 | The University of Hong Kong | 2017-09-01 – 2021-12-31 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 6 項，表中列出 6 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-dabigatran_etexilate-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-57315 | PRADAXA CAP 110MG | 單一成分 | BOEHRINGER INGELHEIM (HK) LTD | 有效 |
| HK-60516 | PRADAXA CAP 150MG | 單一成分 | BOEHRINGER INGELHEIM (HK) LTD | 有效 |
| HK-57316 | PRADAXA CAP 75MG | 單一成分 | BOEHRINGER INGELHEIM (HK) LTD | 有效 |
| HK-68583 | DABIGATRAN ETEXILATE SANDOZ CAPSULES 110MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-68584 | DABIGATRAN ETEXILATE SANDOZ CAPSULES 150MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 6 張）。

<!-- licenses:end -->

上表未列的另有 HK-68585（SANDOZ 75MG），同為單一成分製劑。

<!-- review:begin hk-lic-20261201s-dabigatran_etexilate-1 -->

> **查核更正（2026-12-01）**：原文為「另有 HK-68585（SANDOZ 75MG），共 6 張有效許可證，均為單一成分製劑。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-dabigatran_etexilate-1 -->

---

<!-- review:begin hk-lf-20261225-dabigatran_etexilate-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Dabigatran Etexilate 在資料中有 6 項註冊，其中 6 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | dabigatran etexilate (as mesilate) | 6 |
| 註冊證持有商 | BOEHRINGER INGELHEIM (HK) LTD | 3 |
| 註冊證持有商 | SANDOZ HONG KONG LIMITED | 3 |
| 製劑類別 | 單一成分 | 6 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 6 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-dabigatran_etexilate-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自 TxGNN 知識圖譜，非仿單內容）：凝血功能障礙、貧血、大球性貧血、腦內出血。作為抗凝血劑，出血風險是核心顧慮，尤其對於預測的新適應症中屬出血型缺陷的族群（如血小板釋放障礙）需格外謹慎。

其他警語、禁忌症與藥物交互作用資料目前缺乏，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 所有預測皆僅有模型分數支持，沒有針對 dabigatran 的臨床試驗，唯一相關文獻也屬間接證據（證據等級 L5）。
- 機轉連結薄弱，且 dabigatran 本身有出血風險，部分預測方向（如血小板功能障礙）的獲益方向存疑。

**若要推進需要：**
- 補充詳細的作用機轉資料，並釐清凝血酶／PAR-1 訊號在膽管纖維化中的角色
- 進行前臨床研究（如膽管炎動物模型）驗證療效
- 取得香港許可證的核准適應症與仿單警語、禁忌症
- 評估肝功能受損或膽管疾病族群的出血風險與安全性

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Dabigatran (dabigatran etexilate) prescribing information, AvPAK](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39ac558a-b375-f3c1-e063-6394a90aa901) |
| 2026-12-01 | 「另有 HK-68585，共 6 張有效」→「上表未列的另有 HK-68585」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 6 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 6 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

