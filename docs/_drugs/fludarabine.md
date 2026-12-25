---
layout: default
title: Fludarabine
parent: 中證據等級 (L3-L4)
nav_order: 383
drugbank_id: DB01073
evidence_level: L3
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Fludarabine"
predicted_indications: ["plasma cell myeloma", "hyperthyroidism", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome", "indolent plasma cell myeloma", "resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "brain small vessel disease 1 with or without ocular anomalies", "myelodysplastic syndrome", "unclassified myelodysplastic syndrome", "partial deletion of the long arm of chromosome 5", "diabetic nephropathy"]
description: "Fludarabine：預測新適應症為漿細胞骨髓瘤 (plasma cell myeloma)（證據等級 L3）。香港藥劑製品註冊：3 張（有效 3 張）"
---

# Fludarabine
{: .fs-9 }

證據等級: **L3** | 預測適應症: **10** 個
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

## Fludarabine: 漿細胞骨髓瘤 (plasma cell myeloma)
{: .text-alpha }

## 一句話總結

Fludarabine 是一種嘌呤核苷類似物，屬於抗代謝類細胞毒性藥物。
TxGNN 模型預測它可能對**漿細胞骨髓瘤 (plasma cell myeloma)** 有效。
目前有 **多項臨床試驗**與**多篇文獻**涉及此方向，但多為移植前處理或 CAR-T 淋巴清除情境，證據等級為 **L3**。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 漿細胞骨髓瘤 (plasma cell myeloma) |
| TxGNN 預測分數 | 0.9982 |
| 證據等級 | L3 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Proceed with Guardrails |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Fludarabine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Fludarabine phosphate 會迅速轉換為具活性的 2-fluoro-ara-ATP，其似乎經由抑制 DNA 聚合酶 α、核糖核苷酸還原酶及 DNA 引子酶而抑制 DNA 合成。」英文原文："Fludarabine phosphate is rapidly converted to active 2-fluoro-ara-ATP, which appears to inhibit DNA synthesis through inhibition of DNA polymerase alpha, ribonucleotide reductase and DNA primase."（[DailyMed: fludarabine phosphate prescribing information, Hisun Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=291f6ee2-f5d2-ae6c-e063-6294a90a5951)，版本日期 2026-09-20；查閱日期 2026-11-19）。Fludarabine 為嘌呤核苷類似物，具淋巴細胞清除（lymphodepletion）與免疫抑制作用，這是其在血液惡性腫瘤治療中的主要角色。

在骨髓瘤領域，fludarabine 主要不是單獨的抗骨髓瘤療法，而是作為支持性的處理成分：一是搭配 cyclophosphamide，用於 BCMA 導向 CAR-T 療法（如 idecabtagene vicleucel、ciltacabtagene autoleucel）前的淋巴清除；二是用於異體造血幹細胞移植的減低強度前處理，借助移植物抗骨髓瘤效應。此外，有體外與動物實驗顯示 fludarabine 對骨髓瘤細胞具抑制活性（PMID 17976186），但該研究屬前臨床研究，且文中亦提到其抗骨髓瘤活性仍有爭議。

需注意：已有文獻指出 fludarabine 暴露量與 ide-cel 治療後的毒性相關（PMID 40972962），因此劑量需要適當控管。

## 臨床試驗證據

以下為與預測適應症最相關的試驗，多數以含 fludarabine 的方案為背景，並未單獨檢驗 fludarabine 的療效。

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT03303950](https://clinicaltrials.gov/study/NCT03303950) | Phase 2 | 已終止 | 6 | Busulfan、fludarabine、異體移植與 cyclophosphamide 用於骨髓瘤或骨髓纖維化，樣本極少 |
| [NCT06045806](https://clinicaltrials.gov/study/NCT06045806) | Phase 3 | 進行中（不招募） | 79 | ide-cel 加 lenalidomide 維持 vs. 單用 lenalidomide；fludarabine 屬淋巴清除方案，間接證據 |
| [NCT07764978](https://clinicaltrials.gov/study/NCT07764978) | Phase 3 | 招募中 | 750 | AZD0120（BCMA/CD19 CAR-T）鞏固治療，尚無結果 |
| [NCT01658319](https://clinicaltrials.gov/study/NCT01658319) | Phase 1 | 完成 | 20 | Fludarabine 合併 methoxyamine 用於復發或難治性血液惡性腫瘤，混合疾病族群 |
| [NCT01008462](https://clinicaltrials.gov/study/NCT01008462) | Phase 2 | 完成 | 16 | 自體移植後接非清髓性異體移植，用於高風險淋巴瘤、骨髓瘤或 CLL |
| [NCT00309842](https://clinicaltrials.gov/study/NCT00309842) | Phase 2 | 完成 | 213 | 臍帶血移植，採 cyclophosphamide/fludarabine/TBI 前處理，混合血液疾病 |
| [NCT03093168](https://clinicaltrials.gov/study/NCT03093168) | Phase 1 | 未知 | 10 | BCMA CAR-T，fludarabine 僅作淋巴清除 |
| [NCT00909948](https://clinicaltrials.gov/study/NCT00909948) | Phase 1 | 已終止 | 7 | 非清髓性異體移植後刻意誘導移植物排斥，樣本極少 |
| [NCT00014508](https://clinicaltrials.gov/study/NCT00014508) | Phase 2 | 完成 | 未提供 | 自體移植後接迷你異體移植，用於多發性骨髓瘤 |
| [NCT05020444](https://clinicaltrials.gov/study/NCT05020444) | Phase 1 | 進行中（不招募） | 16 | TriPRIL CAR T 用於復發或難治性骨髓瘤，fludarabine 與 cyclophosphamide 作淋巴清除 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [40972962](https://pubmed.ncbi.nlm.nih.gov/40972962/) | 2025 | 世代研究 | Transplant Cell Ther | Fludarabine 淋巴清除暴露量與 ide-cel 治療後毒性相關 |
| [39365257](https://pubmed.ncbi.nlm.nih.gov/39365257/) | 2025 | 世代研究 | Blood | 真實世界 cilta-cel 用於復發或難治性骨髓瘤的安全性與療效 |
| [38659046](https://pubmed.ncbi.nlm.nih.gov/38659046/) | 2024 | 世代研究 | J Hematol Oncol | LEGEND-2 五年追蹤，BCMA CAR-T 可帶來長期緩解 |
| [35333600](https://pubmed.ncbi.nlm.nih.gov/35333600/) | 2022 | 世代研究 | J Clin Oncol | BCMA 與 CD19 CAR-T 合併治療的長期追蹤 |
| [38483213](https://pubmed.ncbi.nlm.nih.gov/38483213/) | 2024 | Phase 1 研究 | Am J Clin Oncol | Bortezomib、fludarabine、melphalan 合併或不合併全骨髓照射，作為高風險骨髓瘤異體移植前處理 |
| [17310135](https://pubmed.ncbi.nlm.nih.gov/17310135/) | 2007 | 回溯性多中心分析 | Bone Marrow Transplant | Fludarabine 加 treosulfan 減毒前處理用於 34 名骨髓瘤患者，可行 |
| [37701906](https://pubmed.ncbi.nlm.nih.gov/37701906/) | 2023 | Phase 2 | Leuk Res Rep | 分次 busulfan、fludarabine 與移植後 cyclophosphamide，骨髓瘤僅 2 例，樣本極小 |
| [36384767](https://pubmed.ncbi.nlm.nih.gov/36384767/) | 2022 | 回顧 | Med Lett Drugs Ther | Idecabtagene vicleucel 用於骨髓瘤的概述 |
| [35046063](https://pubmed.ncbi.nlm.nih.gov/35046063/) | 2022 | 回顧 | Clin Cancer Res | FDA 對 ide-cel 的核准摘要 |
| [41694366](https://pubmed.ncbi.nlm.nih.gov/41694366/) | 2026 | 回顧 | Front Immunol | 骨髓瘤 CAR-T 控制策略 |

<!-- review:begin hk-lt-20261225-fludarabine-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Fludarabine 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT05624554](https://clinicaltrials.gov/study/NCT05624554) | A Study of Nemtabrutinib vs Chemoimmunotherapy for Participants With Previously Untreated Chronic Lymphocytic Leukemia/Small Lymphocytic Lymphoma (CLL… | Phase 3 | Active Not Recruiting | 300 | Queen Mary Hospital ( Site 2500) | 2023-03-16 – 2031-03-17 |
| [NCT05477589](https://clinicaltrials.gov/study/NCT05477589) | Studying Conditioning Regimen In Pediatric Transplantation - AML , SCRIPT-AML | Phase 3 | Recruiting | 170 | Department of Pediatrics and Adolescent Medicine, Hong King Children's Hospital | 2022-06-07 – 2033-12-30 |
| [NCT00562965](https://clinicaltrials.gov/study/NCT00562965) | Study Comparing Inotuzumab Ozogamicin In Combination With Rituximab Versus Defined Investigator's Choice In Follicular Non-Hodgkin's Lymphoma (NHL) | Phase 3 | Terminated | 29 | Prince of Wales Hospital · Queen Mary Hospital | 2007-11 – 2011-04 |
| [NCT05653271](https://clinicaltrials.gov/study/NCT05653271) | ACE1831 in Adult Subjects With Relapsed/ Refractory CD20-expressing B-cell Malignancies | Phase 1 | Completed | 16 | Queen Mary Hospital | 2023-01-21 – 2026-03-31 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 4 項，表中列出 4 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-fludarabine-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-60491 | FLUDALYM LYOPHILISATE FOR SOLUTION FOR INJECTION OR INFUSION 50MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-58036 | FLUDARABIN EBEWE SOL FOR INJ 50MG/2ML | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-64955 | FLUDARABINE PHOSPHATE POWDER FOR SOLUTION FOR INJECTION OR INFUSION 50MG | 單一成分 | JINDUN PHARMA (H.K.) LIMITED | 有效 |

<!-- licenses:end -->

本藥在香港含本藥成分的許可證皆為單一成分製劑，張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表。

<!-- review:begin hk-lic-20261201s-fludarabine-1 -->

> **查核更正（2026-12-01）**：原文為「本藥在香港共有 3 張單一成分有效許可證，目前無已取消者。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-fludarabine-1 -->

<!-- review:begin hk-lf-20261225-fludarabine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Fludarabine 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | fludarabine phosphate | 3 |
| 註冊證持有商 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITED | 1 |
| 註冊證持有商 | SANDOZ HONG KONG LIMITED | 1 |
| 註冊證持有商 | JINDUN PHARMA (H.K.) LIMITED | 1 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-fludarabine-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（嘌呤核苷類似物） |
| 骨髓抑制風險 | 高（已有文獻指出可造成顯著骨髓抑制及其他毒性） |
| 致吐性分級 | 低 |
| 監測項目 | 全血球計數（含分類）、肝腎功能；留意神經毒性與感染徵象 |
| 處置防護 | 需依細胞毒性藥物處置規範操作 |

詳細警語與注意事項請參考原廠仿單。

## 安全性考量

- **藥物交互作用**：資料顯示共有 100 筆交互作用紀錄，其中中度者包括 Metronidazole、Rosuvastatin、Simvastatin、Tinidazole；輕度者為 Levofloxacin；其餘多為分級未明（如 Doxycycline、Cimetidine、Amphotericin B、Omeprazole、Metformin 等）。
- 與 ide-cel 合用時，fludarabine 暴露量與毒性相關（PMID 40972962），需控管劑量。

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- Fludarabine 已廣泛用於骨髓瘤相關的移植前處理與 CAR-T 淋巴清除，多項臨床研究與回溯分析支持其在這些情境的可行性。
- 但這些證據多為單臂或回溯性研究，沒有隨機試驗檢驗 fludarabine 本身，且它是支持性成分，而非獨立的抗骨髓瘤療法，因此證據等級為 L3。

**若要推進需要：**
- 補充作用機轉資料，釐清 fludarabine 在骨髓瘤中的角色。
- 針對 CAR-T 淋巴清除，建立劑量與暴露量的監測及調整方案（考量腎功能與毒性）。
- 取得本地原廠仿單，確認警語、禁忌症與核准適應症。
- 設計比較不同前處理或淋巴清除方案的前瞻性研究，以區分 fludarabine 的獨立貢獻。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: fludarabine phosphate prescribing information, Hisun Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=291f6ee2-f5d2-ae6c-e063-6294a90a5951) |
| 2026-12-01 | 「3 張單一成分有效、無已取消」→「皆為單一成分」＋指向表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 4 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

