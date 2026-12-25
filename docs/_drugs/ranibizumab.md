---
layout: default
title: Ranibizumab
parent: 僅模型預測 (L5)
nav_order: 756
evidence_level: L5
indication_count: 9
monitor_inn: "RANIBIZUMAB"
predicted_indications: ["tetanic cataract", "immature cataract", "craniostenosis cataract", "diabetes mellitus type 2 associated cataract", "mature cataract", "cortical cataract", "nuclear senile cataract", "senile cataract", "hemorrhagic disease of newborn"]
last_modified_at: 2026-11-24
description: "Ranibizumab：預測新適應症為手足搐搦性白內障 (tetanic cataract)（證據等級 L5）。原適應症：知識圖譜記錄的關聯疾病：糖尿病視網膜病變、黃斑部病變、糖尿病黃斑部水腫、視網膜動脈阻塞、早產兒視網膜病變等"
---

# Ranibizumab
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

## Ranibizumab：從視網膜血管疾病到白內障（tetanic cataract）
{: .text-alpha }

## 一句話總結

Ranibizumab 是一種眼內注射的抗 VEGF 藥物，知識圖譜記錄的相關疾病為糖尿病視網膜病變、黃斑部病變與糖尿病黃斑部水腫等眼底疾病。
TxGNN 模型預測它可能對**手足搐搦性白內障 (tetanic cataract)** 有效，但**沒有任何臨床試驗或文獻直接研究此疾病**，屬於僅有模型預測的階段（L5）。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜記錄的關聯疾病：糖尿病視網膜病變、黃斑部病變、糖尿病黃斑部水腫、視網膜動脈阻塞、早產兒視網膜病變等（香港許可證資料未提供核准適應症文字） |
| 預測新適應症 | 手足搐搦性白內障 (tetanic cataract) |
| TxGNN 預測分數 | 0.9999 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ranibizumab 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Ranibizumab 產品與活性形式 VEGF-A（包括此分子具生物活性的裂解形式 VEGF110）的受體結合位點結合。VEGF-A 已被證實在眼部血管新生及血管阻塞模型中會引起新生血管形成及滲漏，並被認為與新生血管性 AMD、mCNV、DR、DME 及 RVO 後黃斑水腫的病理生理機制有關。」英文原文："Ranibizumab products bind to the receptor binding site of active forms of VEGF-A, including the biologically active, cleaved form of this molecule, VEGF110. VEGF-A has been shown to cause neovascularization and leakage in models of ocular angiogenesis and vascular occlusion and is thought to contribute to pathophysiology of neovascular AMD, mCNV, DR, DME and macular edema following RVO."（[DailyMed: Nufymco (ranibizumab-leyk) prescribing information, Zydus Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=05ed75bc-ae21-480b-9be4-cbc51689dd8a)，版本日期 2026-11-05；查閱日期 2026-11-19）。Ranibizumab 為抗 VEGF（血管內皮生長因子）藥物，臨床上用於視網膜血管與新生血管相關疾病。

手足搐搦性白內障繼發於低血鈣或副甲狀腺功能低下，並非 VEGF 驅動的病程，機轉上看不出合理的抗 VEGF 作用途徑。此高分來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病（如糖尿病白內障、視網膜疾病等已知眼科適應症）之間的相似性，而非生物學證據。

同一批高分預測還包括未成熟、成熟、皮質性、核性、老年性白內障等。這些預測分數幾乎相同（0.9999），多數同樣缺乏直接證據，顯示模型是以「眼科疾病鄰近性」判斷，解讀時須謹慎。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無直接針對手足搐搦性白內障的文獻。

<!-- review:begin hk-lt-20261225-ranibizumab-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Ranibizumab 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01846273](https://clinicaltrials.gov/study/NCT01846273) | Visual Outcome in Patients With Symptomatic Macular Polypoidal Choroidal Vasculopathy (PCV) Treated With Either Ranibizumab as Monotherapy or Combined… | Phase 4 | Completed | 321 | Novartis Investigative Site | 2013-08-07 – 2017-03-02 |
| [NCT00674323](https://clinicaltrials.gov/study/NCT00674323) | Efficacy and Safety of Verteporfin Added to Ranibizumab in the Treatment of Symptomatic Macular Polypoidal Choroidal Vasculopathy | Phase 4 | Completed | 61 | Novartis Investigative Site | 2008-04 |
| [NCT02462928](https://clinicaltrials.gov/study/NCT02462928) | A Safety and Efficacy Study of Abicipar Pegol in Participants With Neovascular Age-related Macular Degeneration | Phase 3 | Completed | 939 | The University of Hong Kong · The Chinese University of Hong Kong Hongkong eye hospital | 2015-06-25 – 2019-06-19 |
| [NCT01922102](https://clinicaltrials.gov/study/NCT01922102) | Efficacy and Safety of Ranibizumab 0.5 vs Verteporfin PDT in Patients With Visual Impairment Due to Choroidal Neovascularization Secondary to Patholog… | Phase 3 | Completed | 457 | Novartis Investigative Site | 2013-09-11 – 2016-09-14 |
| [NCT00989989](https://clinicaltrials.gov/study/NCT00989989) | Efficacy and Safety of Ranibizumab (Intravitreal Injections) in Patients With Visual Impairment Due to Diabetic Macular Edema | Phase 3 | Completed | 396 | Novartis Investigative Site | 2009-09 – 2011-08 |
| [NCT01976338](https://clinicaltrials.gov/study/NCT01976338) | Ranibizumab Intravitreal Injections Versus Sham Control in Patients With Branch Retinal Vein Occlusion (BRVO) | Phase 3 | Completed | 283 | Novartis Investigative Site | 2013-11-12 – 2016-03-28 |
| [NCT06176352](https://clinicaltrials.gov/study/NCT06176352) | A Study to Evaluate the Efficacy and Safety of Faricimab in Patients With Choroidal Neovascularization Secondary to Pathologic Myopia | Phase 3 | Completed | 280 | The University of Hong Kong · Hong Kong Eye Hospital | 2024-03-06 – 2026-05-22 |
| [NCT01217944](https://clinicaltrials.gov/study/NCT01217944) | Efficacy and Safety of Ranibizumab in Patients With Visual Impairment Due to Choroidal Neovascularization Secondary to Pathologic Myopia | Phase 3 | Completed | 277 | Novartis Investigative Site | 2010-10 – 2012-08 |
| [NCT01976312](https://clinicaltrials.gov/study/NCT01976312) | Ranibizumab Intravitreal Injections Versus Sham Control in Patients With Central Retinal Vein Occlusion (CRVO) | Phase 3 | Completed | 252 | Novartis Investigative Site | 2013-11-12 – 2016-03-14 |
| [NCT05126966](https://clinicaltrials.gov/study/NCT05126966) | A Study Of The Effectiveness And Safety Of A 36-Week Refill Regimen For The Port Delivery System With Ranibizumab Vs Aflibercept Treat & Extend In Sub… | Phase 3 | Withdrawn | 0 | Queen Mary Hospital; Department of Ophthalmology · Hong Kong Eye Hospital; CUHK Eye Centre | 2023-12-29 – 2026-01-30 |
| [NCT00713518](https://clinicaltrials.gov/study/NCT00713518) | Phase II Open Label Multicenter Study For Age Related Macular Degeneration Comparing PF-04523655 Versus Lucentis In The Treatment Of Subjects With CNV… | Phase 2 | Completed | 152 | Pfizer Investigational Site | 2009-11 – 2011-07 |
| [NCT02222207](https://clinicaltrials.gov/study/NCT02222207) | Regorafenib Eye Drops: Investigation of Efficacy and Safety in Neovascular Age Related Macular Degeneration | Phase 2 | Terminated | 52 | Hong Kong · Kowloon | 2014-10 – 2015-06 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 12 項，表中列出 12 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-ranibizumab-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-65166 | LUCENTIS SOLUTION FOR INJECTION 2.3MG/0.23ML (VIAL+FILTER NEEDLE PACK) | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-68384 | LUCENTIS SOLUTION FOR INJECTION IN PRE-FILLED SYRINGE 10MG/ML | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-63860 | LUCENTIS SOLUTION FOR INJECTION IN PRE-FILLED SYRINGE 10MG/ML | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證皆為單一成分製劑，持有者為 Novartis Pharmaceuticals (HK) Limited。

<!-- review:begin hk-lic-20261201s-ranibizumab-1 -->

> **查核更正（2026-12-01）**：原文為「三張許可證皆為單一成分製劑，持有者為 Novartis Pharmaceuticals (HK) Limited，狀態皆為有效。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-ranibizumab-1 -->

<!-- review:begin hk-lf-20261225-ranibizumab-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Ranibizumab 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | ranibizumab | 3 |
| 註冊證持有商 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 3 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-ranibizumab-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（非仿單文字）：眼部感染性疾病、結膜炎。

其他安全性資訊（警語、禁忌、藥物交互作用）請參考原廠仿單。

另外，檢索到一則個案報告，描述玻璃體內注射 ranibizumab 後發生囊袋阻塞症候群（capsular block syndrome，PMID 38476863），屬不良事件，並非療效，但提示眼內注射在晶體相關疾病上需留意。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗或文獻直接研究手足搐搦性白內障，證據等級為 L5。
- 疾病成因（低血鈣）與抗 VEGF 機轉無明顯關聯，分數來自 TxGNN 模型（深度學習），可能只是反映模型學到的相關疾病之間的相似性，而非生物學證據。

**若要推進需要：**
- 取得 ranibizumab 的作用機轉資料，並釐清是否有任何晶體病變相關的 VEGF 路徑。
- 取得香港仿單的核准適應症、警語與禁忌資料。
- 若仍想探索，需先有前臨床或機轉研究，證明對晶體混濁有作用，再考慮臨床試驗。
- 其他白內障亞型（如糖尿病相關）目前的文獻都只涉及視網膜併發症處置，並非白內障本身的療效，也不建議以此作為推進依據。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Nufymco (ranibizumab-leyk) prescribing information, Zydus Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=05ed75bc-ae21-480b-9be4-cbc51689dd8a) |
| 2026-12-01 | 「三張…狀態皆有效」→「上表所列皆為單一成分」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 12 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

