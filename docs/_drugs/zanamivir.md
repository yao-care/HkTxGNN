---
layout: default
title: Zanamivir
parent: 僅模型預測 (L5)
nav_order: 948
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Zanamivir：預測新適應症為腎盂腎炎 (Pyelonephritis)（證據等級 L5）。原適應症：流行性感冒 (Influenza)"
monitor_inn: "ZANAMIVIR"
predicted_indications: ["pyelonephritis", "disorder of tyrosine metabolism"]
---

# Zanamivir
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

## Zanamivir：從流行性感冒到腎盂腎炎
{: .text-alpha }

## 一句話總結

Zanamivir 是一種神經胺酸酶抑制劑，原本用於治療流行性感冒。
TxGNN 模型預測它可能對**腎盂腎炎 (Pyelonephritis)** 有效，但目前**沒有任何臨床試驗與相關文獻**支持這個方向，僅有模型預測分數。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 流行性感冒 (Influenza) |
| 預測新適應症 | 腎盂腎炎 (Pyelonephritis) |
| TxGNN 預測分數 | 0.9984 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Zanamivir 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Zanamivir 是一種對流感病毒具有活性的抗病毒藥物。[…] Zanamivir 是流感病毒神經胺酸酶（NA）的抑制劑；此酶可將病毒顆粒自受感染細胞的質膜釋出，並促進病毒在呼吸道內擴散。在神經胺酸酶抑制試驗中，zanamivir 對 N1 至 N9 所有 NA 酶亞型均具活性。」英文原文："Zanamivir is an antiviral drug with activity against influenza virus. […] Zanamivir is an inhibitor of influenza virus neuraminidase (NA), an enzyme that releases viral particles from the plasma membrane of infected cells and promotes virus spread in the respiratory tract. In neuraminidase inhibition assays, zanamivir is active against all NA enzyme subtypes N1 to N9."（[DailyMed: Relenza (zanamivir) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b4e68930-4e6d-4d27-b1f0-abf60d12e28d)，版本日期 2026-07-23；查閱日期 2026-11-19）。根據已知資訊，Zanamivir 是病毒神經胺酸酶抑制劑，其在流感中的療效已被證實。

然而，腎盂腎炎主要由細菌（如大腸桿菌）引起，Zanamivir 並不針對這些病原體。此外，吸入型 Zanamivir 的全身暴露量低，難以在腎臟或泌尿道達到有效濃度。部分細菌雖表現類似神經胺酸酶的唾液酸酶，但沒有證據顯示這與腎盂腎炎的治療效果有關。

因此，這項預測的分數來自 TxGNN 模型（深度學習），較可能反映模型學到的與「感染」相關疾病之間的相似性，而不是生物學證據或以機轉為基礎的訊號。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

<!-- review:begin hk-lt-20261225-zanamivir-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Zanamivir 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01231620](https://clinicaltrials.gov/study/NCT01231620) | A Study of Intravenous Zanamivir Versus Oral Oseltamivir in Adults and Adolescents Hospitalized With Influenza | Phase 3 | Completed | 626 | GSK Investigational Site | 2011-01-15 – 2015-03-18 |
| [NCT00979667](https://clinicaltrials.gov/study/NCT00979667) | A Clinical Trial Comparing Oseltamivir With Placebo And Zanamivir With Control As First Line Treatment For Human Swine Influenza Infection | Phase 3 | Terminated | 4 | Fanling Family Medicine Centre · Sai Ying Pun Jockey Club General Outpatient Clinic | 2009-10 – 2010-10 |
| [NCT01014988](https://clinicaltrials.gov/study/NCT01014988) | Safety Study to Assess IV Zanamivir for Treatment of Influenza Infection in Patients Who Are in Hospital | Phase 2 | Completed | 202 | GSK Investigational Site | 2009-11 – 2015-02 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 3 項，表中列出 3 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-zanamivir-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-45843 | RELENZA POWDER FOR ORAL INHALATION 5MG | 單一成分 | GLAXOSMITHKLINE LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-zanamivir-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Zanamivir 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | zanamivir | 1 |
| 註冊證持有商 | GLAXOSMITHKLINE LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-zanamivir-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自藥物－疾病關聯資料，非仿單原文）：癲癇、慢性阻塞性肺病 (COPD)、支氣管疾病、譫妄。這些需由仿單進一步確認。
- **藥物交互作用**：共查得 8 筆。
  - 中度：人類胰島素（吸入型，速效）
  - 嚴重度未分級：Clarithromycin、Loratadine、Montelukast、Ketotifen、Fexofenadine、Ibuprofen、Diclofenac

其餘警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 證據僅有模型預測分數（L5），沒有臨床試驗或文獻支持。
- 機轉上不合理：Zanamivir 不作用於細菌性病原體，且吸入後全身暴露量低。

**若要推進需要：**
- 取得 Zanamivir 的作用機轉資料，並釐清是否對泌尿道病原體有任何活性
- 取得香港仿單的警語與禁忌症
- 取得任何支持腎盂腎炎的臨床前或臨床證據；若無，不建議進一步投入

---

*補充：TxGNN 排名第二的預測「酪胺酸代謝異常 (Disorder of Tyrosine Metabolism)」分數為 0.9902，但檢索到的 3 篇文獻都是流感神經胺酸酶抑制劑的抗藥性或檢測方法研究，與酪胺酸代謝疾病無關，應是關鍵字（tyrosine）造成的假關聯，同樣屬 L5、建議 Hold。*

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Relenza (zanamivir) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b4e68930-4e6d-4d27-b1f0-abf60d12e28d) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 3 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

