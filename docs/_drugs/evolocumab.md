---
layout: default
title: Evolocumab
parent: 僅模型預測 (L5)
nav_order: 359
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "Evolocumab"
predicted_indications: ["symptomatic form of hemophilia in female carriers", "familial apolipoprotein C-II deficiency", "thrombocytopenic purpura", "factor XI deficiency", "hemophilia A with vascular abnormality", "disease of catalytic activity"]
description: "Evolocumab：預測新適應症為女性帶因者的症狀型血友病 (symptomatic form of hemophilia in female carriers)（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Evolocumab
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

## Evolocumab: 女性帶因者的症狀型血友病 (symptomatic form of hemophilia in female carriers)
{: .text-alpha }

## 一句話總結

Evolocumab 是一種 PCSK9 抑制型單株抗體，原本用於治療同型合子家族性高膽固醇血症與症候群性血脂異常。
TxGNN 模型預測它可能對**女性帶因者的症狀型血友病 (symptomatic form of hemophilia in female carriers)** 有效，但目前**沒有任何臨床試驗或文獻**支持這個方向，且機轉上找不到合理的關聯，僅屬模型推測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 女性帶因者的症狀型血友病 (symptomatic form of hemophilia in female carriers) |
| TxGNN 預測分數 | 0.9982 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Evolocumab 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Evolocumab 是一種針對人類前蛋白轉化酶枯草桿菌蛋白酶/kexin 第 9 型（PCSK9）的人類單株 IgG2 抗體。PCSK9 與肝細胞表面的低密度脂蛋白受體（LDLR）結合，以促進 LDLR 在肝臟內的降解。」英文原文："Evolocumab is a human monoclonal IgG2 directed against human proprotein convertase subtilisin kexin type 9 (PCSK9). PCSK9 binds to the low-density lipoprotein receptor (LDLR) on the surface of hepatocytes to promote LDLR degradation within the liver."（[DailyMed: Repatha (evolocumab) prescribing information, Amgen USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cd61e902-166d-4aa6-9f3c-a18c1008d07e)，版本日期 2026-10-12；查閱日期 2026-11-19）。根據已知資訊，Evolocumab 是針對 PCSK9 的單株抗體。PCSK9 會促進 LDL 受體降解，抑制它可增加 LDL 受體數量並降低 LDL-C。它在家族性高膽固醇血症等血脂疾病中的療效已被確立。

然而，女性帶因者的症狀型血友病，成因是 X 染色體連鎖變異造成凝血因子 VIII 或 IX 不足，與 LDL 受體或 PCSK9 路徑無關。Evolocumab 不會補充或提升凝血因子，因此**找不到合理的機轉關聯**。

TxGNN 模型（深度學習）給出的高分（0.9982）可能反映模型從相關疾病之間學到的相似性，並非生物學證據，也沒有臨床或文獻佐證，不應直接視為療效訊號。

其他排名前 10 的預測（如家族性 ApoC-II 缺乏症、血栓性血小板減少紫斑症、第 XI 因子缺乏症等）同樣沒有試驗或文獻支持。其中僅 ApoC-II 缺乏症與脂質代謝有間接關聯，但 Evolocumab 主要降低 LDL-C，對三酸甘油酯影響有限，也無法矯正脂蛋白脂解酶的活化缺陷，療效仍屬推測。

---

## 臨床試驗證據

目前無相關臨床試驗登記

---

## 文獻證據

目前無相關文獻

---

<!-- review:begin hk-lt-20261225-evolocumab-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Evolocumab 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01764633](https://clinicaltrials.gov/study/NCT01764633) | Further Cardiovascular Outcomes Research With PCSK9 Inhibition in Subjects With Elevated Risk | Phase 3 | Completed | 27564 | Research Site | 2013-02-08 – 2016-11-11 |
| [NCT01854918](https://clinicaltrials.gov/study/NCT01854918) | Open-label Extension Study of Evolocumab (AMG 145) in Adults With Hyperlipidemia and Mixed Dyslipidemia | Phase 3 | Completed | 3681 | Research Site | 2013-04-23 – 2018-05-31 |
| [NCT01763866](https://clinicaltrials.gov/study/NCT01763866) | LDL-C Assessment With PCSK9 Monoclonal Antibody Inhibition Combined With Statin Therapy-2 | Phase 3 | Completed | 2067 | Research Site | 2013-01-15 – 2013-12-04 |
| [NCT02207634](https://clinicaltrials.gov/study/NCT02207634) | Evaluating PCSK9 Binding antiBody Influence oN coGnitive HeAlth in High cardiovascUlar Risk Subjects | Phase 3 | Completed | 1974 | Research Site | 2014-09-10 – 2016-11-11 |
| [NCT01763918](https://clinicaltrials.gov/study/NCT01763918) | Reduction of LDL-C With PCSK9 Inhibition in Heterozygous Familial Hypercholesterolemia Disorder Study-2 | Phase 3 | Completed | 331 | Research Site | 2013-02-07 – 2013-12-19 |
| [NCT01763905](https://clinicaltrials.gov/study/NCT01763905) | Goal Achievement After Utilizing an Anti-PCSK9 Antibody in Statin Intolerant Subjects -2 | Phase 3 | Completed | 307 | Research Site | 2013-01-24 – 2013-11-19 |
| [NCT01624142](https://clinicaltrials.gov/study/NCT01624142) | Trial Assessing Long Term USe of PCSK9 Inhibition in Subjects With Genetic LDL Disorders | Phase 2/3 | Completed | 300 | Research Site | 2012-06-01 – 2018-05-11 |
| [NCT01588496](https://clinicaltrials.gov/study/NCT01588496) | Trial Evaluating PCSK9 Antibody in Subjects With LDL Receptor Abnormalities | Phase 2/3 | Completed | 58 | Research Site | 2012-04-05 – 2014-01-31 |
| [NCT01439880](https://clinicaltrials.gov/study/NCT01439880) | Open Label Study of Long Term Evaluation Against LDL-C Trial | Phase 2 | Completed | 1324 | Research Site | 2011-10-07 – 2018-06-20 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 9 項，表中列出 9 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-evolocumab-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-64509 | REPATHA SOLUTION FOR INJECTION IN PRE-FILLED SYRINGE 140MG/ML | 單一成分 | AMGEN HONG KONG LIMITED | 有效 |
| HK-64510 | REPATHA SOLUTION FOR INJECTION IN PRE-FILLED AUTOINJECTOR 140MG/ML | 單一成分 | AMGEN HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證皆由 AMGEN HONG KONG LIMITED 持有。

<!-- review:begin hk-lic-20261201s-evolocumab-1 -->

> **查核更正（2026-12-01）**：原文為「兩張許可證皆由 AMGEN HONG KONG LIMITED 持有，狀態為有效。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-evolocumab-1 -->

---

<!-- review:begin hk-lf-20261225-evolocumab-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Evolocumab 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | evolocumab | 2 |
| 註冊證持有商 | AMGEN HONG KONG LIMITED | 2 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-evolocumab-1 -->

## 安全性考量

- **藥物交互作用**：藥理資料庫僅顯示 Evolocumab 與其作用標的 PCSK9（proprotein convertase subtilisin/kexin type 9）的結合關係，屬藥理作用本身，並非臨床上的藥物間交互作用。

其餘警語與禁忌症資料不足，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自模型分數，沒有任何臨床試驗或文獻佐證（證據等級 L5），機轉上也與 PCSK9/LDL 受體路徑無關。
- 缺少仿單的警語與禁忌資料，且作用機轉欄位尚未補齊，無法進入安全性篩選。

**若要推進需要：**
- 補齊香港衛生署仿單的警語、禁忌症與核准適應症文字
- 補齊 Evolocumab 的作用機轉資料（可由 DrugBank 取得）
- 先以文獻檢索或前臨床研究，確認 PCSK9 抑制與凝血因子缺乏之間是否存在任何生物學連結
- 若上述查證仍找不到合理依據，建議改為優先評估與脂質代謝較相關的預測（例如家族性 ApoC-II 缺乏症），並先蒐集初步證據

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Repatha (evolocumab) prescribing information, Amgen USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cd61e902-166d-4aa6-9f3c-a18c1008d07e) |
| 2026-12-01 | 「兩張許可證皆由 AMGEN HONG KONG LIMI…」→「上表所列許可證皆由 AMGEN HONG KONG LI…」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 9 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

