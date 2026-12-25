---
layout: default
title: Pemetrexed
parent: 僅模型預測 (L5)
nav_order: 674
evidence_level: L5
indication_count: 3
monitor_inn: "PEMETREXED"
predicted_indications: ["pleural adenomatoid tumor", "pericardium cancer", "iminoglycinuria"]
last_modified_at: 2026-11-24
description: "Pemetrexed：預測新適應症為Pleural adenomatoid tumor（證據等級 L5）。香港藥劑製品註冊：17 張（有效 17 張）"
---

# Pemetrexed
{: .fs-9 }

證據等級: **L5** | 預測適應症: **3** 個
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

## Pemetrexed: Pleural adenomatoid tumor
{: .text-alpha }

## 一句話總結

Pemetrexed 是一種抗葉酸類的化療藥物，知識圖譜中記錄其原適應症為非小細胞肺癌與惡性胸膜間皮瘤。
TxGNN 模型預測它可能對**心包膜癌 (Pericardium Cancer)** 有效，目前**沒有臨床試驗**，僅有 **17 篇文獻**（以病例報告、小型病例系列與一般性間皮瘤回顧為主），且未見直接證明其在心包膜部位療效的研究。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Pleural adenomatoid tumor |
| TxGNN 預測分數 | 0.9999 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 17 張／共 17 張） |
| 許可證數 | 17 張（有效 17 張） |
| 建議決策 | Hold（列為研究問題，暫不推進） |

> 說明：本報告以預測排名第 1 的「胸膜腺瘤樣瘤」以外，選擇文獻最完整的「心包膜癌」作為主要討論對象。排名第 1 與第 3 的預測（胸膜腺瘤樣瘤、亞胺基甘胺酸尿症）無任何臨床試驗或文獻，詳見後文「其他預測」。

## 為什麼這個預測合理？

根據美國 FDA 核准的 Pemetrexed 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Pemetrexed為葉酸類似物代謝抑制劑，可干擾細胞複製所必需的葉酸依賴性代謝過程。體外研究顯示，pemetrexed可抑制胸苷酸合成酶（TS）、二氫葉酸還原酶（DHFR）及甘胺醯胺核糖核苷酸甲醯基轉移酶（GARFT），這些均為參與胸苷及嘌呤核苷酸從頭生物合成的葉酸依賴性酵素。」英文原文："Pemetrexed is a folate analog metabolic inhibitor that disrupts folate-dependent metabolic processes essential for cell replication. In vitro studies show that pemetrexed inhibits thymidylate synthase (TS), dihydrofolate reductase (DHFR), and glycinamide ribonucleotide formyltransferase (GARFT), which are folate-dependent enzymes involved in the de novo biosynthesis of thymidine and purine nucleotides."（[DailyMed: Pemfexy (pemetrexed) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=caef07ce-066b-4c48-98dc-974b05ebbbe0)，版本日期 2026-06-18；查閱日期 2026-11-19）。根據已知資訊，Pemetrexed 屬於抗葉酸類抗代謝藥物，一般認為其作用在於抑制胸苷酸合成酶 (thymidylate synthase)、二氫葉酸還原酶 (DHFR) 與 GARFT 等葉酸依賴酵素，阻斷 DNA 合成。

原發性心包膜間皮瘤在組織學上與惡性胸膜間皮瘤屬於同一類疾病，而知識圖譜中記錄 pemetrexed 與惡性胸膜間皮瘤有關聯（常與鉑類藥物併用），因此從機轉與疾病相似性推論，用於心包膜間皮瘤具有合理性。

不過這是由胸膜間皮瘤外推而來的間接證據。現有文獻多為個案報告，例如以 carboplatin 加 pemetrexed 治療後腫瘤有反應的個案，無法確立療效。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

下列文獻皆未直接以前瞻性研究評估 pemetrexed 在心包膜癌的療效。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [30594459](https://pubmed.ncbi.nlm.nih.gov/30594459/) | 2019 | Review | Clinical Lung Cancer | 回顧 103 例已發表的原發性心包膜間皮瘤，整理危險因子、治療模式與預後，目前無治療共識 |
| [17936406](https://pubmed.ncbi.nlm.nih.gov/17936406/) | 2008 | Review | Lung Cancer | 一名 44 歲男性接受 carboplatin 加 pemetrexed 後腫瘤有反應，再以放射線鞏固，後續進展 |
| [17762349](https://pubmed.ncbi.nlm.nih.gov/17762349/) | 2007 | 病例報告 | J Thorac Oncol | 心包膜間皮瘤合併肝轉移，對 pemetrexed 加鉑類化療反應良好，無惡化存活期延長 |
| [15955137](https://pubmed.ncbi.nlm.nih.gov/15955137/) | 2005 | Review | Respirology | 惡性胸膜間皮瘤的診斷、評估與處置進展 |
| [18473795](https://pubmed.ncbi.nlm.nih.gov/18473795/) | 2008 | Review | Curr Med Chem | 惡性間皮瘤的分子標的與標靶治療 |
| [22104079](https://pubmed.ncbi.nlm.nih.gov/22104079/) | 2012 | Review | Cancer Treat Rev | 瀰漫性惡性腹膜間皮瘤的治療更新 |
| [26281826](https://pubmed.ncbi.nlm.nih.gov/26281826/) | 2015 | Cohort | Int J Radiat Oncol Biol Phys | 保留肺臟手術後的根治性放射治療用於惡性胸膜間皮瘤的存活與失敗模式 |
| [36602504](https://pubmed.ncbi.nlm.nih.gov/36602504/) | 2022 | 病例報告 | Heart Surg Forum | 以心包切開術確診的原發性惡性心包膜間皮瘤個案 |
| [32787452](https://pubmed.ncbi.nlm.nih.gov/32787452/) | 2020 | 病例報告 | J Investig Med High Impact Case Rep | 以腹部症狀表現的惡性間皮瘤個案 |
| [20035722](https://pubmed.ncbi.nlm.nih.gov/20035722/) | 2010 | 前臨床 | Biochem Biophys Res Commun | 間皮瘤細胞對 capecitabine 抗藥性的表觀遺傳機制；提及標準治療為 pemetrexed 加 cisplatin |

<!-- review:begin hk-lt-20261225-pemetrexed-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Pemetrexed 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT02486718](https://clinicaltrials.gov/study/NCT02486718) | Study to Assess Safety and Efficacy of Atezolizumab (MPDL3280A) Compared to Best Supportive Care Following Chemotherapy in Patients With Lung Cancer [… | Phase 3 | Completed | 1280 | Prince of Wales Hosp | 2015-10-31 – 2026-08-26 |
| [NCT05555732](https://clinicaltrials.gov/study/NCT05555732) | Datopotamab Deruxtecan (Dato-DXd) and Pembrolizumab With or Without Platinum Chemotherapy in 1L Non-Small Cell Lung Cancer (TROPION-Lung07) | Phase 3 | Active Not Recruiting | 1233 | Tuen Mun Hospital · Prince of Wales Hospital / The Chinese University of Hong Kong · Queen Mary Hospital | 2023-01-11 – 2031-05-11 |
| [NCT03164616](https://clinicaltrials.gov/study/NCT03164616) | Study of Durvalumab + Tremelimumab With Chemotherapy or Durvalumab With Chemotherapy or Chemotherapy Alone for Patients With Lung Cancer (POSEIDON). | Phase 3 | Active Not Recruiting | 1186 | Research Site | 2017-06-01 – 2027-11-15 |
| [NCT05502237](https://clinicaltrials.gov/study/NCT05502237) | Zimberelimab and Domvanalimab in Combination With Chemotherapy Versus Pembrolizumab With Chemotherapy in Patients With Untreated Metastatic Non-Small… | Phase 3 | Active Not Recruiting | 1021 | Queen Elizabeth Hospital · Queen Mary Hospital · Prince of Wales Hospital | 2022-10-12 – 2029-01 |
| [NCT03178552](https://clinicaltrials.gov/study/NCT03178552) | A Study to Evaluate the Efficacy and Safety of Multiple Targeted Therapies as Treatments for Participants With Non-Small Cell Lung Cancer (NSCLC) | Phase 2/3 | Active Not Recruiting | 1000 | Queen Mary Hospital · Prince of Wales Hosp | 2017-09-22 – 2027-06-30 |
| [NCT03768063](https://clinicaltrials.gov/study/NCT03768063) | A Study in Patients Previously Enrolled in a Genentech and/or F. Hoffmann-La Roche Ltd Sponsored Atezolizumab Study | Phase 3 | Active Not Recruiting | 1000 | Queen Mary Hospital | 2019-02-28 – 2028-07-05 |
| [NCT02542293](https://clinicaltrials.gov/study/NCT02542293) | Study of Durvalumab With Tremelimumab Versus SoC as 1st Line Therapy in Metastatic Non Small-Cell Lung Cancer (NSCLC) (NEPTUNE) | Phase 3 | Active Not Recruiting | 953 | Research Site | 2015-11-03 – 2026-12-31 |
| [NCT06312137](https://clinicaltrials.gov/study/NCT06312137) | A Study to Assess Efficacy and Safety of Pembrolizumab With or Without Sacituzumab Tirumotecan (MK- 2870) in Adult Participants With Resectable Non Sm… | Phase 3 | Recruiting | 780 | Queen Mary Hospital ( Site 3400) · Hong Kong United Oncology Centre ( Site 3403) · Queen Elizabeth Hospital ( Site 3402) | 2024-04-03 – 2034-10-23 |
| [NCT04988295](https://clinicaltrials.gov/study/NCT04988295) | A Study of Amivantamab and Lazertinib in Combination With Platinum-Based Chemotherapy Compared With Platinum-Based Chemotherapy in Patients With Epide… | Phase 3 | Active Not Recruiting | 776 | Queen Mary Hospital | 2021-11-17 – 2028-07-03 |
| [NCT06417814](https://clinicaltrials.gov/study/NCT06417814) | A Study to Investigate the Efficacy and Safety of Dato-DXd With or Without Osimertinib Compared With Platinum Based Doublet Chemotherapy in Participan… | Phase 3 | Active Not Recruiting | 768 | Research Site | 2024-10-04 – 2028-09-27 |
| [NCT00806819](https://clinicaltrials.gov/study/NCT00806819) | Lume Lung 2 : BIBF 1120 Plus Pemetrexed Compared to Placebo Plus Pemetrexed in 2nd Line Nonsquamous NSCLC | Phase 3 | Completed | 718 | Boehringer Ingelheim Investigational Site | 2008-12 – 2015-12 |
| [NCT00418886](https://clinicaltrials.gov/study/NCT00418886) | Efficacy Study Comparing ZD6474 in Combination With Pemetrexed and Pemetrexed Alone in 2nd Line NSCLC Patients | Phase 3 | Completed | 698 | Research Site | 2007-01 – 2023-02-14 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 48 項，表中列出 12 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-pemetrexed-1 -->

## 香港上市資訊

以下為部分主要許可證（香港含本藥成分的許可證皆為單一成分製劑，核准適應症文字未於資料中提供）：

<!-- review:begin hk-lic-20261201s-pemetrexed-1 -->

> **查核更正（2026-12-01）**：原文為「以下為主要許可證（共 17 張，皆為單一成分製劑，核准適應症文字未於資料中提供），僅列出 5 張：」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-pemetrexed-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-53331 | ALIMTA POWDER FOR CONC FOR SOLN FOR INF 500MG | 單一成分 | ELI LILLY ASIA, INC. | 有效 |
| HK-58016 | ALIMTA POWDER FOR CONC FOR SOLN FOR INF 100MG | 單一成分 | ELI LILLY ASIA, INC. | 有效 |
| HK-64687 | PEMETREXED POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 100MG | 單一成分 | CHEMILLENNIUM INTERNATIONAL (HK) LIMITED | 有效 |
| HK-64688 | PEMETREXED POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 500MG | 單一成分 | CHEMILLENNIUM INTERNATIONAL (HK) LIMITED | 有效 |
| HK-64649 | PEMETREXED SANDOZ POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 100MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 17 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-pemetrexed-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Pemetrexed 在資料中有 17 項註冊，其中 17 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | pemetrexed (as disodium) | 17 |
| 註冊證持有商 | ELI LILLY ASIA, INC. | 2 |
| 註冊證持有商 | CHEMILLENNIUM INTERNATIONAL (HK) LIMITED | 2 |
| 註冊證持有商 | GOLDEN BILLION HEALTH PRODUCTS LIMITED O/B GOLDEN BILLION HEALTH PRODUCTS LIMITED | 2 |
| 註冊證持有商 | UNITED ITALIAN CORP (HK) LTD | 2 |
| 註冊證持有商 | ADVAGEN (H.K.) LIMITED | 2 |
| 註冊證持有商 | 其餘 5 項 | 7 |
| 製劑類別 | 單一成分 | 17 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 17 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-pemetrexed-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（抗葉酸類抗代謝藥物） |
| 骨髓抑制風險 | 知識圖譜記錄的禁忌關聯包含嗜中性白血球低下、血小板低下、顆粒球缺乏症與貧血，顯示骨髓抑制為重要風險 |
| 致吐性分級 | 請參考原廠仿單 |
| 監測項目 | 全血球計數（含分類）、腎功能、肝功能 |
| 處置防護 | 請參考原廠仿單，並依細胞毒性藥物處置規範操作 |

## 安全性考量

- **知識圖譜記錄的禁忌關聯（非仿單文字）**：腎臟疾病、腎功能不全、血小板低下、嗜中性白血球低下、顆粒球缺乏症、貧血、巨球性貧血、輸尿管積膿。
- **藥物交互作用**：資料庫共記錄 100 筆，顯示的項目皆為中度等級，包括：
  - 腎毒性藥物：amphotericin B（含各種劑型）、vancomycin、kanamycin、neomycin、polymyxin B
  - 組織胺 H2 受體阻斷劑：famotidine、ranitidine、cimetidine
  - 其他：metformin、acetylsalicylic acid（阿斯匹靈）、mesalazine、balsalazide、olsalazine、amoxicillin、levofloxacin、sapropterin

  本藥經腎臟排除，併用腎毒性藥物或影響腎小管分泌的藥物時須特別留意。

警語與禁忌的仿單文字目前未取得，請參考原廠仿單。

## 其他預測

- **胸膜腺瘤樣瘤 (Pleural Adenomatoid Tumor)**，分數 0.9999，證據等級 L5，建議 Hold：無臨床試驗與文獻。
- **亞胺基甘胺酸尿症 (Iminoglycinuria)**，分數 0.9997，證據等級 L5，建議 Hold：無臨床試驗與文獻。這是良性遺傳性腎小管轉運異常，非增生性疾病，使用細胞毒性藥物風險效益不佳，應降低優先順序。

## 結論與下一步

**決策：Hold（列為研究問題）**

**理由：**
- 心包膜癌（主要為原發性心包膜間皮瘤）有機轉上的合理外推，但現有證據只有個案報告、病例系列與一般性回顧，沒有針對此疾病的臨床試驗，亦無文獻直接證明療效。依證據等級規則，證據等級定為 L5。
- 另兩個預測（胸膜腺瘤樣瘤、亞胺基甘胺酸尿症）缺乏機轉依據與證據，不建議推進。

**若要推進需要：**
- 取得 pemetrexed 完整的作用機轉資料
- 取得香港仿單的警語、禁忌與核准適應症文字
- 系統性蒐集心包膜間皮瘤使用 pemetrexed 加鉑類的病例，評估反應率與存活期
- 評估設計罕見疾病的前瞻性研究或登錄研究的可行性
- 針對腎功能不全與血球低下族群建立安全性監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Pemfexy (pemetrexed) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=caef07ce-066b-4c48-98dc-974b05ebbbe0) |
| 2026-12-01 | 「共 17 張皆單一成分…列 5 張」→「部分主要許可證，皆為單一成分」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 17 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 12 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

