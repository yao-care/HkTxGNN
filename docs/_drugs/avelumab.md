---
layout: default
title: Avelumab
parent: 僅模型預測 (L5)
nav_order: 87
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Avelumab：預測新適應症為人類皰疹病毒 8 型相關腫瘤 (human herpesvirus 8-related tumor)（證據等級 L5）。原適應症：皮膚神經內分泌癌（Merkel 細胞癌）"
monitor_inn: "Avelumab"
predicted_indications: ["human herpesvirus 8-related tumor", "middle ear neuroendocrine tumor", "malignant cutaneous granular cell skin tumor", "ectomesenchymoma", "adenosine deaminase deficiency", "reticular dysgenesis", "Immunoerythromyeloid hypoplasia", "non-severe combined immunodeficiency", "kidney pelvis sarcomatoid transitional cell carcinoma"]
---

# Avelumab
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

## Avelumab：從皮膚神經內分泌癌到人類皰疹病毒 8 型相關腫瘤
{: .text-alpha }

## 一句話總結

Avelumab 是一種抗 PD-L1 單株抗體，原本用於皮膚神經內分泌癌（Merkel 細胞癌）的治療。
TxGNN 模型預測它可能對**人類皰疹病毒 8 型相關腫瘤 (human herpesvirus 8-related tumor)** 有效，
但目前**沒有任何臨床試驗或文獻**支持，僅有模型預測分數。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 皮膚神經內分泌癌（Merkel 細胞癌） |
| 預測新適應症 | 人類皰疹病毒 8 型相關腫瘤 (human herpesvirus 8-related tumor) |
| TxGNN 預測分數 | 0.9997 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Avelumab 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「PD-L1 可表現於腫瘤細胞及腫瘤浸潤免疫細胞上，並可能促成腫瘤微環境中抗腫瘤免疫反應的抑制。PD-L1 與 T 細胞及抗原呈現細胞上的 PD-1 及 B7.1 受體結合後，會抑制細胞毒性 T 細胞活性、T 細胞增生及細胞激素生成。[…] Avelumab 與 PD-L1 結合，並阻斷 PD-L1 與其受體 PD-1 及 B7.1 之間的交互作用。」英文原文："PD-L1 may be expressed on tumor cells and tumor-infiltrating immune cells and can contribute to the inhibition of the anti-tumor immune response in the tumor microenvironment. Binding of PD-L1 to the PD-1 and B7.1 receptors found on T cells and antigen presenting cells suppresses cytotoxic T-cell activity, T-cell proliferation, and cytokine production. […] Avelumab binds PD-L1 and blocks the interaction between PD-L1 and its receptors PD-1 and B7.1."（[DailyMed: Bavencio (avelumab) prescribing information, EMD Serono, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5cd725a1-2fa4-408a-a651-57a7b84b2118)，版本日期 2026-09-22；查閱日期 2026-11-19）。根據已知資訊，Avelumab 是抗 PD-L1 的單株抗體，
可解除腫瘤對 T 細胞的免疫抑制，其在原適應症（Merkel 細胞癌）中的療效已被證實。

人類皰疹病毒 8 型相關腫瘤（如卡波西肉瘤）由病毒驅動，常表現 PD-L1，
因此免疫檢查點阻斷在生物學上有合理性。其他 PD-1/PD-L1 藥物已在卡波西肉瘤中被探索，
但本報告所彙整的資料中沒有 Avelumab 的相關試驗或文獻，支持僅來自 TxGNN 預測分數。

**其他預測適應症的觀察：**
- **泌尿上皮相關**（前列腺尿道泌尿上皮癌、腎盂肉瘤樣移行細胞癌）：Avelumab 已核准用於局部晚期或轉移性泌尿上皮癌的第一線維持治療，生物學上最為接近，屬間接證據（證據等級 L4）。但本次彙整資料中沒有針對這些部位的試驗或文獻。
- **原發性免疫缺陷類**（腺苷脫胺酶缺乏症、網狀發育不全、非嚴重複合型免疫缺陷等）：機轉上缺乏合理性，且免疫調節可能帶來免疫相關風險；其高分來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據。
- **其他罕見腫瘤**（中耳神經內分泌腫瘤、惡性皮膚顆粒細胞瘤、外胚間葉瘤）：僅有網路鄰近性或相似性推論，沒有臨床證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin hk-lt-20261225-avelumab-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Avelumab 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT02718417](https://clinicaltrials.gov/study/NCT02718417) | Avelumab in Previously Untreated Patients With Epithelial Ovarian Cancer (JAVELIN OVARIAN 100) | Phase 3 | Terminated | 998 | Queen Elizabeth Hospital · The University of Hong Kong | 2016-05-19 – 2019-05-16 |
| [NCT02603432](https://clinicaltrials.gov/study/NCT02603432) | A Study Of Avelumab In Patients With Locally Advanced Or Metastatic Urothelial Cancer (JAVELIN Bladder 100) | Phase 3 | Completed | 700 | Department of Clinical Oncology | 2016-04-25 – 2023-03-28 |
| [NCT02580058](https://clinicaltrials.gov/study/NCT02580058) | A Study Of Avelumab Alone Or In Combination With Pegylated Liposomal Doxorubicin Versus Pegylated Liposomal Doxorubicin Alone In Patients With Platinu… | Phase 3 | Completed | 566 | Princess Margaret Hospital · University of Hong Kong | 2015-12-21 – 2022-07-12 |
| [NCT04562441](https://clinicaltrials.gov/study/NCT04562441) | NPC - AXEL Study : Axitinib-Avelumab | Phase 2 | Completed | 13 | Department of Clinical Oncology, Prince of Wales Hospital, The Chinese University of Hong Kong | 2021-05-06 – 2024-11-07 |
| [NCT03826589](https://clinicaltrials.gov/study/NCT03826589) | Avelumab With Axitinib in Persistent or Recurrent Cervical Cancer After Platinum-based Chemotherapy | N/A | Completed | 23 | The University of Hong Kong | 2019-06-01 – 2024-07-01 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 5 項，表中列出 5 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-avelumab-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-65956 | BAVENCIO CONCENTRATE FOR SOLUTION FOR INFUSION 200MG/10ML | 單一成分 | MERCK PHARMACEUTICAL (HK) LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-avelumab-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Avelumab 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | avelumab | 1 |
| 註冊證持有商 | MERCK PHARMACEUTICAL (HK) LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-avelumab-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 免疫治療（抗 PD-L1 單株抗體） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單的警語與注意事項 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

## 安全性考量

- **藥物交互作用**：資料庫顯示 3 項嚴重（Major）等級的交互作用，分別為：
  - Lenalidomide
  - Pomalidomide
  - Thalidomide

其餘警語與禁忌症，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測新適應症（HHV-8 相關腫瘤）僅有 TxGNN 預測分數，沒有臨床試驗或文獻，證據等級為 L5。
- 香港仿單的警語與禁忌資料尚未取得，無法進行安全性篩選。

**若要推進需要：**
- 取得並解析香港衛生署的仿單（警語、禁忌症、核准適應症）
- 補充詳細的作用機轉資料（MOA）
- 針對 HHV-8 相關腫瘤（如卡波西肉瘤）系統性檢索 PD-1/PD-L1 抑制劑的臨床試驗與文獻
- 若要優先評估，可考慮機轉較接近的泌尿上皮癌亞型（前列腺尿道、腎盂肉瘤樣變異），並針對這些部位檢索專屬證據
- 評估與 Lenalidomide、Pomalidomide、Thalidomide 併用的風險與處置方式（這類藥物常用於卡波西肉瘤等情境）

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Bavencio (avelumab) prescribing information, EMD Serono, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5cd725a1-2fa4-408a-a651-57a7b84b2118) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 5 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

