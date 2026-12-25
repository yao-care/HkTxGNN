---
layout: default
title: Ribavirin
parent: 高證據等級 (L1-L2)
nav_order: 768
evidence_level: L1
indication_count: 9
monitor_inn: "RIBAVIRIN"
predicted_indications: ["chronic hepatitis B virus infection", "hepatoportal sclerosis", "primitive portal vein thrombosis", "hepatopulmonary syndrome", "early-onset familial noncirrhotic portal hypertension", "hepatic porphyria", "IgG4-related pachymeningitis", "eosinophilic angiocentric fibrosis", "IgG4-related mediastinitis"]
last_modified_at: 2026-11-24
description: "Ribavirin：預測新適應症為慢性 B 型肝炎（證據等級 L1）。原適應症：香港許可證資料中未載明核准適應症文字"
---

# Ribavirin
{: .fs-9 }

證據等級: **L1** | 預測適應症: **9** 個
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

## Ribavirin：從 C 型肝炎到慢性 B 型肝炎
{: .text-alpha }

## 一句話總結

Ribavirin（利巴韋林）在知識圖譜中記錄的已知用途為慢性 C 型肝炎與呼吸道融合病毒感染。
TxGNN 模型預測它可能對**慢性 B 型肝炎 (Chronic Hepatitis B Virus Infection)** 有效，
目前有 **15 個臨床試驗**和 **20 篇文獻**與此方向相關，但其中直接以 B 型肝炎為對象的研究有限，且多為合併干擾素的療法。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證資料中未載明核准適應症文字；知識圖譜記錄的關聯為慢性 C 型肝炎、呼吸道融合病毒感染 |
| 預測新適應症 | 慢性 B 型肝炎 |
| TxGNN 預測分數 | 0.9986 |
| 證據等級 | L1（依規則為候選上限，詳見下方說明） |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

**關於證據等級：** 有 2 個已完成的 Phase 3 試驗與 B 型肝炎直接相關性較高的只有 NCT00114361（完成，n=138，且為合併 peginterferon 的療法）；NCT00154869 狀態為「未知」，NCT03759782 狀態亦為「未知」，均不算已完成。因此嚴格來說不符合「≥2 個已完成 Phase 3 RCT」的 L1 條件。NCT00114361 為 1 個已完成的 Phase 3 試驗，且為合併療法、無法分離 ribavirin 單獨貢獻，本報告保守地將證據等級評為 **L2**（以此為準）。

> 更正：快速總覽中的證據等級以 **L2** 為準。

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ribavirin 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Ribavirin是一種抗病毒藥物。[…] Ribavirin在臨床上發揮抗病毒療效的機轉尚未完全明瞭。在組織培養中，ribavirin對多種RNA病毒具有直接抗病毒活性。Ribavirin可提高數種RNA病毒基因體的突變頻率，而ribavirin三磷酸在生化反應中可抑制HCV聚合酶。」英文原文："Ribavirin is an antiviral drug. […] The mechanism by which ribavirin contributes to its antiviral efficacy in the clinic is not fully understood. Ribavirin has direct antiviral activity in tissue culture against many RNA viruses. Ribavirin increases the mutation frequency in the genomes of several RNA viruses and ribavirin triphosphate inhibits HCV polymerase in a biochemical reaction."（[DailyMed: ribavirin prescribing information, Aurobindo Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eee304d0-c2ea-44f4-97d9-92a414d31b6c)，版本日期 2024-02-06；查閱日期 2026-11-19）。根據已知資訊，Ribavirin 是核苷類似物，具廣譜抗病毒活性（一般認為涉及抑制 IMPDH、耗竭 GTP 以及免疫調節），在 C 型肝炎與呼吸道融合病毒感染的用途已有知識圖譜記錄。

C 型與 B 型肝炎同屬慢性病毒性肝炎，臨床上常使用相似的干擾素療法，這可能是模型給出高分的原因。不過，ribavirin 單用對 B 型肝炎病毒的抑制作用很弱，若有效益，較可能來自與干擾素合併時的免疫調節，而不是直接抑制病毒複製。TxGNN 的高分也可能反映肝炎與抗病毒網路的相近性，本身不足以證明療效。

## 臨床試驗證據

以下列出與 B 型肝炎較相關的試驗（其餘多為 C 型肝炎試驗，ribavirin 僅為背景用藥，未列入）：

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00114361](https://clinicaltrials.gov/study/NCT00114361) | Phase 3 | 完成 | 138 | 比較 peginterferon alfa-2a 加 ribavirin 與 peginterferon 單用於 HBeAg 陰性慢性 B 型肝炎；為最直接的證據，但屬合併療法 |
| [NCT00275938](https://clinicaltrials.gov/study/NCT00275938) | Phase 2/3 | 完成 | 120 | 干擾素 alpha-2b 加 ribavirin 治療慢性 B 型肝炎的先導研究 |
| [NCT00154869](https://clinicaltrials.gov/study/NCT00154869) | Phase 3 | 未知 | 320 | peginterferon alfa-2a 加 ribavirin 用於 C/B 型肝炎共同感染；開放標籤 |
| [NCT03759782](https://clinicaltrials.gov/study/NCT03759782) | Phase 3 | 未知 | 24 | 探討 ribavirin 的免疫調節作用，與 B 型肝炎核苷類似物併用的先導試驗 |
| [NCT00117533](https://clinicaltrials.gov/study/NCT00117533) | Phase 4 | 未知 | 20 | peginterferon alfa-2b 加 ribavirin 用於 B 型合併 D 型肝炎的先導研究 |

## 文獻證據

多數文獻為 B 型與 C 型肝炎的綜述，未見以 ribavirin 治療 B 型肝炎的隨機對照試驗。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [32664198](https://pubmed.ncbi.nlm.nih.gov/32664198/) | 2020 | Review | Viruses | HCV/HBV 共同感染；HCV RNA 陽性者過去建議 peginterferon 加 ribavirin |
| [24659886](https://pubmed.ncbi.nlm.nih.gov/24659886/) | 2014 | Review | World J Gastroenterol | HCV/HBV 雙重感染的治療與預後更新 |
| [11160766](https://pubmed.ncbi.nlm.nih.gov/11160766/) | 2001 | Review | Annu Rev Med | 慢性 B 型與 C 型肝炎目前治療策略 |
| [16838649](https://pubmed.ncbi.nlm.nih.gov/16838649/) | 2006 | Review | Nihon Rinsho | HCV-HBV 感染；C 型肝炎以 peginterferon alpha-2b 加 ribavirin 療效最佳 |
| [25048716](https://pubmed.ncbi.nlm.nih.gov/25048716/) | 2015 | Review | Hepatology | B 型與 C 型肝炎抗病毒治療的免疫學層面 |

<!-- review:begin hk-lt-20261225-ribavirin-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Ribavirin 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01318694](https://clinicaltrials.gov/study/NCT01318694) | Efficacy and Safety of Alisporivir Triple Therapy in Chronic Hepatitis C Genotype 1 Treatment-naïve Participants | Phase 3 | Completed | 1081 | Novartis Investigative Site | 2011-03 – 2013-08 |
| [NCT01616524](https://clinicaltrials.gov/study/NCT01616524) | Safety and Efficacy Study of Pegylated Interferon Lambda With and Without Daclatasvir, Compared to Pegylated Interferon Alfa, Plus Ribavirin in Subjec… | Phase 3 | Completed | 880 | Local Institution | 2012-07 – 2014-09 |
| [NCT01447394](https://clinicaltrials.gov/study/NCT01447394) | Safety and Efficacy Study of Pegylated Interferon Lambda Versus Pegylated Interferon Alfa, Plus Ribavirin in Subjects With Hepatitis C | Phase 3 | Withdrawn | 0 | Local Institution | 2012-03 – 2014-08 |
| [NCT04276688](https://clinicaltrials.gov/study/NCT04276688) | Lopinavir/ Ritonavir, Ribavirin and IFN-beta Combination for nCoV Treatment | Phase 2 | Completed | 127 | University of Hong Kong, Queen Mary Hospital | 2020-02-10 – 2020-03-31 |
| [NCT04494399](https://clinicaltrials.gov/study/NCT04494399) | IFN Beta-1b and Ribavirin for Covid-19 | Phase 2 | Unknown | 96 | The University of Hong Kong, Queen Mary Hospital | 2020-07-29 – 2022-08-01 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 5 項，表中列出 5 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-ribavirin-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-37449 | ROBAVIN CAP 100MG | 單一成分 | JULIUS CHEN & COMPANY (HK) LIMITED | 有效 |

<!-- licenses:end -->

此為單一成分製劑，狀態見上表。

<!-- review:begin hk-lic-20261201s-ribavirin-1 -->

> **查核更正（2026-12-01）**：原文為「此為單一成分製劑，狀態為有效。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-ribavirin-1 -->

<!-- review:begin hk-lf-20261225-ribavirin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Ribavirin 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | ribavirin | 1 |
| 註冊證持有商 | JULIUS CHEN & COMPANY (HK) LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-ribavirin-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯（非仿單內容）：** 慢性阻塞性肺病、氣喘、肝硬化、鐮刀型貧血、溶血性貧血、貧血、全血球減少、心肌梗塞、冠狀動脈疾病、間質性肺病、腎功能不全、自體免疫性肝炎、胰臟炎、類肉瘤病等。
- **藥物交互作用：** 資料庫查得 100 筆，等級多為未知，例如 calcitriol、pantoprazole、glimepiride、mesalazine、doxycycline、metformin、omeprazole、prednisone 等。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 唯一直接、已完成的 B 型肝炎 Phase 3 試驗為合併 peginterferon 的療法，無法判斷 ribavirin 的單獨貢獻；其餘試驗多為 C 型肝炎，ribavirin 僅是背景用藥。
- 安全性資料不足，且知識圖譜顯示多項禁忌關聯（尤其貧血與心肺疾病）。

**若要推進需要：**
- 取得 NCT00114361 的完整結果，評估 ribavirin 相對於 peginterferon 單用的增益。
- 補齊香港仿單的警語、禁忌症與核准適應症。
- 補充作用機轉資料，釐清 ribavirin 對 B 型肝炎的免疫調節假說。
- 追蹤 NCT03759782 的結果，並考慮設計 ribavirin 併用核苷類似物的對照試驗。

**其他預測適應症（肝門脈硬化、原發性門靜脈血栓、肝肺症候群、早發家族性非肝硬化性門脈高壓、肝性卟啉症、IgG4 相關肥厚性腦膜炎、嗜酸性血管中心性纖維化、IgG4 相關縱隔炎）：** 均缺乏支持其療效的研究，證據等級皆為 L5，建議 Hold。肝性卟啉症的文獻多為 ribavirin 合併療法期間誘發卟啉症的個案報告，並非療效證據。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: ribavirin prescribing information, Aurobindo Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eee304d0-c2ea-44f4-97d9-92a414d31b6c) |
| 2026-12-01 | 「此為單一成分製劑，狀態為有效。…」→「此為單一成分製劑，狀態見上表。…」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 5 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

