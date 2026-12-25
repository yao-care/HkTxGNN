---
layout: default
title: Prednisolone Acetate
parent: 僅模型預測 (L5)
nav_order: 727
evidence_level: L5
indication_count: 10
monitor_inn: "PREDNISOLONE ACETATE"
predicted_indications: ["conjunctival folliculosis", "parasitic conjunctivitis", "chronic follicular conjunctivitis", "serous conjunctivitis except viral", "papillary conjunctivitis", "Angelucci syndrome", "pseudomembranous conjunctivitis", "acute hemorrhagic conjunctivitis", "vernal conjunctivitis", "postinfectious vasculitis"]
last_modified_at: 2026-11-24
description: "Prednisolone Acetate：預測新適應症為結膜濾泡增生症 (Conjunctival Folliculosis)（證據等級 L5）。原適應症：香港許可證未提供核准適應症文字"
---

# Prednisolone Acetate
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

## Prednisolone Acetate：從葡萄膜炎到結膜濾泡增生症
{: .text-alpha }

## 一句話總結

Prednisolone Acetate 是局部用皮質類固醇，知識圖譜中記錄的相關疾病包括葡萄膜炎、結膜炎、虹彩睫狀體炎等眼部發炎性疾病。
TxGNN 模型預測它可能對**結膜濾泡增生症 (Conjunctival Folliculosis)** 有效，但這項預測目前**沒有任何臨床試驗或文獻**直接支持。
在本次預測的 10 個候選適應症中，證據最完整的是**春季結膜炎**與**乳突狀結膜炎**，但現有證據仍屬間接。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證未提供核准適應症文字；知識圖譜記錄的相關疾病包括葡萄膜炎、結膜炎、虹彩睫狀體炎等（僅為知識圖譜關聯，非核准適應症） |
| 預測新適應症 | 結膜濾泡增生症 (Conjunctival Folliculosis) |
| TxGNN 預測分數 | 0.9974 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效 4 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Prednisolone Acetate 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Prednisolone 是一種合成的腎上腺皮質類固醇藥物，主要具有糖皮質素特性。其中部分特性重現內生性糖皮質類固醇的生理作用，但其他特性則不一定反映任何腎上腺激素的正常功能；這些特性僅在投予大劑量治療劑量的本藥後才會出現。」英文原文："Prednisolone is a synthetic adrenocortical steroid drug with predominantly glucocorticoid properties. Some of these properties reproduce the physiological actions of endogenous glucocorticosteroids, but others do not necessarily reflect any of the adrenal hormones' normal functions; they are seen only after administration of large therapeutic doses of the drug."（[DailyMed: Orapred Odt (prednisolone sodium phosphate) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e379543-c4cf-4e72-953b-db15b7f0c2a1)，版本日期 2025-06-03；查閱日期 2026-11-19）。Prednisolone Acetate 屬於皮質類固醇，局部使用時可抑制眼表發炎反應。TxGNN 模型（深度學習）的預測分數可能反映模型從相關疾病間學到的相似性，並非生物學證據；該模型預測其與多種葡萄膜炎及結膜炎相關疾病有關聯。

結膜濾泡增生症與已記錄的結膜炎屬於同一類眼表疾病，因此模型給出高分。不過這類病症常為良性或可自行緩解，且病因（感染性、毒性或過敏性）須先釐清。機轉上合理，但沒有藥物專屬的證據支持。

### 其他預測適應症概況

| 排名 | 預測疾病 | 分數 | 證據等級 | 說明 |
|------|---------|------|---------|------|
| 2 | 寄生蟲性結膜炎 | 0.9974 | L5 | 僅有預測；未配合抗寄生蟲治療時，類固醇可能使感染惡化 |
| 3 | 慢性濾泡性結膜炎 | 0.9974 | L5 | 僅有預測；須先確認病因 |
| 4 | 非病毒性漿液性結膜炎 | 0.9974 | L5 | 僅有預測；分類不具特異性 |
| 5 | 乳突狀結膜炎 | 0.9972 | L5 | 僅有同類藥物 loteprednol 的間接資料，無直接研究 |
| 6 | Angelucci 症候群 | 0.9972 | L5 | 僅有預測 |
| 7 | 偽膜性結膜炎 | 0.9971 | L5 | 僅有個案層級文獻，未檢驗本藥 |
| 8 | 急性出血性結膜炎 | 0.9970 | L5 | 為自限性病毒感染；活動性病毒感染使用類固醇有風險 |
| 9 | 春季結膜炎 | 0.9958 | L5 | 有一項實驗性過敏性結膜炎模型比較研究，但非直接針對該疾病 |
| 10 | 感染後血管炎 | 0.9944 | L5 | 局部眼用給藥的全身暴露有限，相關性存疑 |

> 註：乳突狀結膜炎、偽膜性結膜炎與春季結膜炎的現有資料多為相關疾病、同類藥物（loteprednol）、其他藥物（cyclosporine）或個案報告，並無直接以 Prednisolone Acetate 研究該疾病者，故依規則一律評為 L5。

## 臨床試驗證據

針對首位預測（結膜濾泡增生症）：目前無相關臨床試驗登記。

下列為其他預測適應症的間接試驗：

| 試驗編號 | 階段 | 狀態 | 人數 | 對應疾病 | 主要發現 |
|---------|------|------|------|---------|---------|
| [NCT01437982](https://clinicaltrials.gov/study/NCT01437982) | Phase 4 | 完成 | 140 | 乳突狀結膜炎 | Lotemax（loteprednol etabonate，非本藥）的上市後安全性監測 |
| [NCT04705584](https://clinicaltrials.gov/study/NCT04705584) | 不適用 | 狀態未知 | 180 | 春季結膜炎 | 比較 cyclosporine 2% 與 tacrolimus 0.3% 作為類固醇替代方案，未確認有本藥組別 |

## 文獻證據

針對首位預測（結膜濾泡增生症）：目前無相關文獻。

下列為其他預測適應症中較相關的文獻（均非直接研究本藥於該疾病）：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [24055903](https://pubmed.ncbi.nlm.nih.gov/24055903/) | 2013 | 臨床研究 | Cornea | 在實驗性過敏性結膜炎模型中，比較 cyclosporine A、epinastine 與 prednisolone acetate 1% 對過敏性發炎的作用 |
| [9713785](https://pubmed.ncbi.nlm.nih.gov/9713785/) | 1998 | 臨床研究 | Journal of Glaucoma | Loteprednol 長期使用期間的眼壓變化 |
| [26984315](https://pubmed.ncbi.nlm.nih.gov/26984315/) | 2016 | Review | Advances in Therapy | 局部眼用類固醇（loteprednol）對眼壓的影響，點出類別安全性議題 |
| [18020605](https://pubmed.ncbi.nlm.nih.gov/18020605/) | 1998 | Review | BioDrugs | Loteprednol 於眼部發炎處置的臨床潛力 |
| [32621983](https://pubmed.ncbi.nlm.nih.gov/32621983/) | 2020 | 個案報告 | J AAPOS | 黴漿菌相關皮疹與黏膜炎的眼部表現，治療包含局部 prednisolone acetate |
| [21434554](https://pubmed.ncbi.nlm.nih.gov/21434554/) | 2011 | 個案報告 | Indian J Tuberc | 原發性結膜結核被誤診為過敏性結膜炎，使用 1% prednisolone acetate 後無改善 |
| [12931748](https://pubmed.ncbi.nlm.nih.gov/12931748/) | 2003 | 世代研究 | Asian Pac J Allergy Immunol | 泰國春季角結膜炎的臨床特徵與治療結果，嚴重病例使用局部類固醇 |

<!-- review:begin hk-lt-20261225-prednisolone_acetate-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Prednisolone Acetate 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT03082092](https://clinicaltrials.gov/study/NCT03082092) | Pre-operative Intravenous Steroid in Total Knee Replacement for Pain Relief and Recovery | Phase 4 | Completed | 60 | Queen Elizabeth Hospital | 2017-06-01 – 2019-06-01 |
| [NCT06472219](https://clinicaltrials.gov/study/NCT06472219) | PREDICATE Trial For Respiratory Tract Infections | Phase 3 | Recruiting | 1300 | Queen Mary Hospital | 2024-12-23 – 2028-12-08 |
| [NCT00519285](https://clinicaltrials.gov/study/NCT00519285) | Aflibercept in Combination With Docetaxel in Metastatic Androgen Independent Prostate Cancer | Phase 3 | Completed | 1224 | Sanofi-Aventis Administrative Office | 2007-08 – 2012-04 |
| [NCT06717347](https://clinicaltrials.gov/study/NCT06717347) | A Study to Evaluate Zilovertamab Vedotin (MK-2140) Combination With Rituximab Plus Cyclophosphamide, Doxorubicin, and Prednisone (R-CHP) Versus Rituxi… | Phase 3 | Recruiting | 1046 | Princess Margaret Hospital ( Site 3202) · Queen Mary Hospital ( Site 3201) | 2025-01-27 – 2032-03-29 |
| [NCT01724021](https://clinicaltrials.gov/study/NCT01724021) | A Study of Participant Preference With Subcutaneous Versus Intravenous MabThera/Rituxan in Participants With CD20+ Diffuse Large B-Cell Lymphoma or CD… | Phase 3 | Completed | 743 | Hong Kong | 2012-12 – 2015-01 |
| [NCT00430677](https://clinicaltrials.gov/study/NCT00430677) | Efficacy and Safety Study of Abatacept to Treat Lupus Nephritis | Phase 2/3 | Terminated | 423 | Local Institution | 2007-06 – 2011-08 |
| [NCT03007147](https://clinicaltrials.gov/study/NCT03007147) | Imatinib Mesylate and Combination Chemotherapy in Treating Patients With Newly Diagnosed Philadelphia Chromosome Positive Acute Lymphoblastic Leukemia | Phase 3 | Active Not Recruiting | 352 | Hong Kong Children's Hospital | 2017-08-08 – 2034-09-30 |
| [NCT06143891](https://clinicaltrials.gov/study/NCT06143891) | A Study to Test an Oral Medicine, Belumosudil, in Combination With Corticosteroids in Participants at Least 12 Years of Age With Newly Diagnosed Chron… | Phase 3 | Active Not Recruiting | 260 | Investigational Site Number : 3440001 | 2024-01-23 – 2028-09-29 |
| [NCT03902912](https://clinicaltrials.gov/study/NCT03902912) | Effect of Prednisolone Treatment on Uterine Natural Killer Cells | Phase 3 | Recruiting | 84 | The Chinese University of Hong Kong | 2019-07-30 – 2028-04-30 |
| [NCT00562965](https://clinicaltrials.gov/study/NCT00562965) | Study Comparing Inotuzumab Ozogamicin In Combination With Rituximab Versus Defined Investigator's Choice In Follicular Non-Hodgkin's Lymphoma (NHL) | Phase 3 | Terminated | 29 | Prince of Wales Hospital · Queen Mary Hospital | 2007-11 – 2011-04 |
| [NCT07190300](https://clinicaltrials.gov/study/NCT07190300) | TulmiSTAR-02: A Phase I/II Open-label Study of Tulmimetostat in Combination With Darolutamide vs. Darolutamide, and Tulmimetostat With Abiraterone in… | Phase 1/2 | Recruiting | 181 | Novartis Investigative Site | 2026-01-13 – 2032-08-02 |
| [NCT03286634](https://clinicaltrials.gov/study/NCT03286634) | ASIA Down Syndrome Acute Lymphoblastic Leukemia 2016 | Phase 2 | Active Not Recruiting | 60 | Prince of Wales Hospital | 2017-04-18 – 2033-03-31 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 15 項，表中列出 12 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-prednisolone_acetate-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-19548 | 1% PRED FORTE STERILE OPHTH SUSP | 單一成分 | ALLERGAN HONG KONG LIMITED | 有效 |
| HK-24139 | ECONOPRED PLUS OPHTHAL SUSP 1% | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-67491 | MITEX EAR DROPS AND CUTANEOUS SUSPENSION FOR DOGS AND CATS (VET) | 複方 | ALFAMEDIC LIMITED | 有效 |
| HK-67882 | SUROLAN EAR DROPS AND CUTANEOUS SUSPENSION (VET) | 複方 | DCH AURIGA (HONG KONG) LIMITED - UNIVERSAL DIVISION | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-prednisolone_acetate-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Prednisolone Acetate 在資料中有 4 項註冊，其中 4 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | prednisolone acetate | 2 |
| 有效成分組合（註冊名單原文） | miconazole nitrate; polymyxin B sulfate; prednisolone acetate | 2 |
| 註冊證持有商 | ALLERGAN HONG KONG LIMITED | 1 |
| 註冊證持有商 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 1 |
| 註冊證持有商 | ALFAMEDIC LIMITED | 1 |
| 註冊證持有商 | DCH AURIGA (HONG KONG) LIMITED - UNIVERSAL DIVISION | 1 |
| 製劑類別 | 單一成分 | 2 |
| 製劑類別 | 複方 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 4 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-prednisolone_acetate-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（來自知識圖譜，非仿單內容）：單純疱疹病毒角膜炎、開角型青光眼、高眼壓、眼部感染性疾病（含黴菌性、病毒性眼部感染與眼結核）、糖尿病及糖尿病酮酸中毒、紫質症等。
- **與預測適應症相關的風險**：局部類固醇可能造成眼壓升高，尤其在慢性或兒童族群（如春季結膜炎）需留意。寄生蟲性及病毒性結膜炎使用類固醇可能使感染惡化。

其餘安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 首位預測（結膜濾泡增生症）沒有任何臨床試驗或文獻，僅有模型分數，證據等級為 L5。
- 其餘候選疾病也沒有直接以 Prednisolone Acetate 研究該疾病的證據，且部分疾病（寄生蟲性、病毒性）使用類固醇有安全疑慮。

**若要推進需要：**
- 取得香港仿單的核准適應症、警語與禁忌資料
- 補充 Prednisolone Acetate 的作用機轉資料
- 優先針對春季結膜炎、乳突狀結膜炎等免疫性發炎型疾病，檢索直接以本藥為對象的研究
- 釐清結膜濾泡增生症的病因分型，再評估是否有使用類固醇的必要
- 制定眼壓監測與感染排除的安全計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Orapred Odt (prednisolone sodium phosphate) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e379543-c4cf-4e72-953b-db15b7f0c2a1) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 4 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 12 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

