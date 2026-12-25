---
layout: default
title: Tenofovir Disoproxil
parent: 僅模型預測 (L5)
nav_order: 859
drugbank_id: DB00300
evidence_level: L5
indication_count: 4
monitor_inn: "TENOFOVIR DISOPROXIL"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia"]
last_modified_at: 2026-11-24
description: "Tenofovir Disoproxil：預測新適應症為貓後天免疫缺乏症候群（證據等級 L5）。原適應症：慢性 B 型肝炎、HIV 感染、愛滋病"
---

# Tenofovir Disoproxil
{: .fs-9 }

證據等級: **L5** | 預測適應症: **4** 個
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

## Tenofovir Disoproxil：從慢性 B 型肝炎與 HIV 到貓後天免疫缺乏症候群
{: .text-alpha }

## 一句話總結

Tenofovir Disoproxil 是核苷酸類逆轉錄酶抑制劑，知識圖譜中記錄的原使用方向為慢性 B 型肝炎、HIV 感染與愛滋病。
TxGNN 模型預測排名第一的新適應症為**貓後天免疫缺乏症候群 (Feline Acquired Immunodeficiency Syndrome)**，屬獸醫領域疾病。
目前**無臨床試驗**，僅有 **1 篇**直接相關的獸醫研究文獻，且該研究為複方抗病毒治療，不能單獨歸因於本藥，證據有限。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 慢性 B 型肝炎、HIV 感染、愛滋病（為知識圖譜中記錄的關聯，非香港許可證文字；已整理的許可證未載明適應症文字） |
| 預測新適應症 | 貓後天免疫缺乏症候群 |
| TxGNN 預測分數 | 0.9995 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 26 張／共 26 張） |
| 許可證數 | 26 張（有效 26 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Tenofovir Disoproxil 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Tenofovir disoproxil fumarate 為一種抗病毒藥物。[…] Tenofovir disoproxil fumarate 為腺苷單磷酸之非環狀核苷膦酸二酯類似物。Tenofovir disoproxil fumarate 須先經二酯水解轉化為 tenofovir，再經細胞酵素進行後續磷酸化，形成 tenofovir diphosphate（TFV-DP），即一種必然性鏈終止劑。」英文原文："Tenofovir disoproxil fumarate is an antiviral drug. […] Tenofovir disoproxil fumarate is an acyclic nucleoside phosphonate diester analog of adenosine monophosphate. Tenofovir disoproxil fumarate requires initial diester hydrolysis for conversion to tenofovir and subsequent phosphorylations by cellular enzymes to form tenofovir diphosphate (TFV-DP), an obligate chain terminator."（[DailyMed: Viread (tenofovir disoproxil fumarate) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33fd6418-fbdc-42ca-a50d-ce2a476a5418)，版本日期 2025-02-18；查閱日期 2026-11-19）。根據已知資訊，Tenofovir 屬於核苷酸類逆轉錄酶抑制劑，可抑制病毒逆轉錄酶。

貓免疫缺乏病毒 (FIV) 是慢病毒，其逆轉錄酶與 HIV 相近，因此在機轉上有一定合理性。FIV 在貓身上造成的免疫功能進行性受損，也與 HIV 在人類身上的表現相似。

不過，這是獸醫適應症，與人類藥物再利用的關聯有限。所提供的唯一文獻是 Dolutegravir、Tenofovir、Emtricitabine 的複方治療研究，無法證明 Tenofovir 單獨有效。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [37112803](https://pubmed.ncbi.nlm.nih.gov/37112803/) | 2023 | 前臨床／獸醫研究 | Viruses | 在感染 FIV 的家貓中評估複方抗反轉錄病毒療法（Dolutegravir、Tenofovir、Emtricitabine）的藥物動力學與臨床結果；研究設計尚未確認 |

**評級說明：** 此文獻直接研究貓免疫缺乏病毒感染，但屬複方治療的前臨床／獸醫研究，且設計未確認，故證據等級以 L5 保守判定。

**其他預測方向（僅供參考）：**
- **猿猴免疫缺乏病毒感染**（排名第 2，分數 0.9995）：有多篇獼猴 SIV/SHIV 暴露前預防研究，顯示 TDF 單用或與 Emtricitabine 併用可提供部分保護，但這些屬動物資料，支持的是原有 HIV 方向，並非新的人類適應症。
- **伴隨共濟失調步態、無語言與皮質白質減少的神經發展障礙**（分數 0.9995）與**已過時的家族性複合型高脂血症**（分數 0.9960）：無臨床試驗、無文獻，亦無已知機轉關聯，僅為模型計算結果；後者的疾病術語已被本體論標為過時，不宜視為可行動的適應症。

<!-- review:begin hk-lt-20261225-tenofovir_disoproxil-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Tenofovir Disoproxil 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT03356834](https://clinicaltrials.gov/study/NCT03356834) | Change of Renal Function and Bone Mineral Density in CHB Patients Switch From TDF to TAF vs. Maintaining TDF | Phase 4 | Completed | 575 | Humanity and Health GI and Liver Centre | 2017-12-01 – 2024-10-31 |
| [NCT00410202](https://clinicaltrials.gov/study/NCT00410202) | Entecavir Plus Adefovir Combination Therapy Versus Entecavir Monotherapy vs Therapy With Adefovir Plus Lamivudine for Chronic Hepatitis B Infected Sub… | Phase 3 | Completed | 629 | Local Institution | 2008-03 – 2012-07 |
| [NCT00507507](https://clinicaltrials.gov/study/NCT00507507) | A Study to Compare Tenofovir DF Versus the Combination of Emtricitabine Plus Tenofovir DF for the Treatment of Chronic Hepatitis B in Patients With No… | Phase 2 | Completed | 126 | Pokfulam · Shatin · Tai Po | 2007-09 – 2012-08 |
| [NCT04891770](https://clinicaltrials.gov/study/NCT04891770) | Study to Evaluate the Safety and Efficacy of Selgantolimod (SLGN)-Containing Combination Therapies for the Treatment of Chronic Hepatitis B (CHB) | Phase 2 | Completed | 103 | Princess Margaret Hospital (Hong Kong) · Queen Mary Hospital · Prince of Wales Hospital，另有 1 間 | 2021-08-14 – 2024-07-19 |
| [NCT02751996](https://clinicaltrials.gov/study/NCT02751996) | A Study Evaluating the Safety, Pharmacokinetics, and Antiviral Efficacy of SB 9200 in Subjects Infected With Chronic HBV | Phase 2 | Completed | 80 | Spring Bank Pharma Research site | 2016-05 – 2020-02-10 |
| [NCT03109730](https://clinicaltrials.gov/study/NCT03109730) | Phase 1b/2a Study of ABI-H0731 in Patients With Chronic Hepatitis B | Phase 1/2 | Completed | 38 | University of Hong Kong | 2017-06-15 – 2018-06-12 |
| [NCT02391805](https://clinicaltrials.gov/study/NCT02391805) | A Study of Treatment With RO6864018 in Virologically Suppressed Participants With Chronic Hepatitis B Virus (HBV) Infection | Phase 2 | Completed | 31 | Queen Mary Hospital · Prince of Wales Hospital; Special Medical Clinic | 2015-05-17 – 2017-10-16 |
| [NCT04465916](https://clinicaltrials.gov/study/NCT04465916) | Study of EYP001a to Assess Its Safety and Anti-viral Effect in CHB Patients in Combination With NA (ETV or TD) | Phase 2 | Terminated | 26 | ENYO PHARMA Investigative site HK01 | 2020-05-12 – 2021-11-25 |
| [NCT04059198](https://clinicaltrials.gov/study/NCT04059198) | Evaluating the Safety and Efficacy of Inarigivir in Non-cirrhotic Treatment Naive Subjects Infected With Hepatitis B Virus | Phase 2 | Terminated | 5 | Queen Mary Hospital · Prince of Wales Hospital | 2019-10-10 – 2020-04-02 |
| [NCT01728935](https://clinicaltrials.gov/study/NCT01728935) | Tenofovir in Asian Chronic Hepatitis B Patients | N/A | Completed | 141 | Department of Medicine, The University of Hong Kong, Queen Mary Hospital | 2008-04 – 2013-03 |
| [NCT01918631](https://clinicaltrials.gov/study/NCT01918631) | A Randomized Controlled Trial on the Efficacy of Tenofovir Disoproxil Fumarate (TDF)-Switch Therapy in Chronic Hepatitis B Patients With Incomplete Re… | N/A | Completed | 36 | Prince of Wales Hospital | 2013-08 – 2017-01-31 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 11 項，表中列出 11 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-tenofovir_disoproxil-1 -->

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。許可證資料未載明核准適應症與劑型。以下列出 5 張主要許可證：

<!-- review:begin hk-lic-20261117-tenofovir_disoproxil-1 -->

> **查核更正（2026-11-24）**：原文為「已整理的許可證共 20 張，皆為單一成分、有效狀態，實際總數至少 20 張，清單可能不完整。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-tenofovir_disoproxil-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-56075 | VIREAD TAB 300MG | 單一成分 | GILEAD SCIENCES HONG KONG LIMITED | 有效 |
| HK-57750 | VIREAD TAB 300MG (IRELAND) | 單一成分 | GILEAD SCIENCES HONG KONG LIMITED | 有效 |
| HK-65885 | TENOFOVIR SANDOZ TABLETS 300MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-65259 | TENOFOVIR DISOPROXIL FUMARATE TABLETS 300MG | 單一成分 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |
| HK-64889 | TENOFOVIR DISOPROXIL FUMARATE TABLETS 300MG | 單一成分 | SINO PACIFIC PHARMA COMPANY LIMITED | 有效 |

上表列出其中 5 張（共 26 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-tenofovir_disoproxil-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Tenofovir Disoproxil 在資料中有 26 項註冊，其中 26 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | tenofovir disoproxil fumarate | 15 |
| 有效成分組合（註冊名單原文） | emtricitabine; tenofovir disoproxil fumarate | 6 |
| 有效成分組合（註冊名單原文） | efavirenz; emtricitabine; tenofovir disoproxil fumarate | 2 |
| 有效成分組合（註冊名單原文） | tenofovir disoproxil (as succinate) | 1 |
| 有效成分組合（註冊名單原文） | doravirine; lamivudine; tenofovir disoproxil fumarate | 1 |
| 有效成分組合（註冊名單原文） | emtricitabine; tenofovir disoproxil (as succinate) | 1 |
| 註冊證持有商 | GILEAD SCIENCES HONG KONG LIMITED | 4 |
| 註冊證持有商 | JACOBSON MARKETING LIMITED | 2 |
| 註冊證持有商 | SANDOZ HONG KONG LIMITED | 2 |
| 註冊證持有商 | LOTUS PHARMACEUTICAL HK LIMITED | 2 |
| 註冊證持有商 | VIATRIS HEALTHCARE HONG KONG LIMITED | 2 |
| 註冊證持有商 | 其餘 13 項 | 14 |
| 製劑類別 | 單一成分 | 16 |
| 製劑類別 | 複方 | 10 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 26 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-tenofovir_disoproxil-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（來自知識圖譜的藥物－疾病關係，並非仿單文字）：肝衰竭、肝病、腎臟疾病、Fanconi 腎小管症候群、乳酸中毒、低磷血症、骨軟化症、佝僂病、脂肪肝、非酒精性脂肪肝炎、C 型肝炎病毒感染、長 QT 症候群、尖端扭轉型心律不整、癲癇、焦慮症、精神分裂症等。實際用藥限制須以原廠仿單為準。
- **藥物交互作用**：資料庫查詢未找到相關紀錄。

其餘警語與禁忌資料缺乏，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 排名第一的預測為獸醫適應症，僅有 1 篇複方治療的前臨床／獸醫文獻，無臨床試驗，且無法歸因於 Tenofovir 單獨作用，證據等級為 L5。
- 其餘預測（SIV 感染等）屬動物模型資料，只支持既有 HIV 方向，並未提供新的人類適應症，也無再利用機會。

**若要推進需要：**
- 補充作用機轉（MOA）資料
- 取得香港衛生署仿單的警語、禁忌與適應症文字
- 若要探討貓 FIV 方向，需要 Tenofovir 單藥的對照研究，並確認獸醫用藥的法規途徑
- 若要尋找人類新適應症，需另行評估其他具有人類疾病證據的預測項目

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「已整理的許可證共 20 張，皆為單一成分、有效狀態，實際總數至少 20 張，清單」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Viread (tenofovir disoproxil fumarate) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33fd6418-fbdc-42ca-a50d-ce2a476a5418) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 26 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 11 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

