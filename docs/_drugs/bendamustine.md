---
layout: default
title: Bendamustine
parent: 高證據等級 (L1-L2)
nav_order: 102
drugbank_id: DB06769
evidence_level: L1
indication_count: 10
monitor_inn: "Bendamustine"
predicted_indications: ["mantle cell lymphoma", "chronic myelogenous leukemia, BCR-ABL1 positive", "Hodgkins lymphoma", "small intestinal Burkitt lymphoma", "small intestinal mucosa-associated lymphoid tissue lymphoma", "thyroid gland mucosa-associated lymphoid tissue lymphoma", "breast mucosa-associated lymphoid tissue lymphoma", "tonsillar lymphoma", "MALT lymphoma", "relapsing-remitting multiple sclerosis"]
last_modified_at: 2026-11-24
description: "Bendamustine：預測新適應症為被套細胞淋巴瘤 (mantle cell lymphoma)（證據等級 L1）。香港藥劑製品註冊：9 張（有效 9 張）"
---

# Bendamustine
{: .fs-9 }

證據等級: **L1** | 預測適應症: **10** 個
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

## Bendamustine：烷化劑（細胞毒性化療藥物） → 被套細胞淋巴瘤 (mantle cell lymphoma)
{: .text-alpha }

## 一句話總結

Bendamustine 是一種兼具烷化與類嘌呤結構特性的細胞毒性化療藥物，TxGNN 模型預測它可能對**被套細胞淋巴瘤 (mantle cell lymphoma)** 有效。
目前資料中有 **多項直接研究被套細胞淋巴瘤的臨床試驗**（包含數個 Phase 3 隨機試驗）與 **多篇相關文獻**（含 RCT）支持這個方向。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 被套細胞淋巴瘤 (mantle cell lymphoma) |
| TxGNN 預測分數 | 0.9963 |
| 證據等級 | L1 |
| 香港上市 | 上市中（有效許可證 9 張／共 9 張） |
| 許可證數 | 9 張（有效 9 張） |
| 建議決策 | Proceed with Guardrails |

## 為什麼這個預測合理？

Bendamustine 是烷化劑，並帶有類嘌呤的結構，可造成 DNA 交聯並誘導 B 細胞惡性腫瘤細胞凋亡。根據美國 FDA 核准的 Bendamustine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Bendamustine 是一種含有類嘌呤苯并咪唑環的雙功能 mechlorethamine 衍生物。Mechlorethamine 及其衍生物會形成親電子性烷基。這些基團會與富含電子的親核性部分形成共價鍵，進而造成 DNA 股間交聯。」英文原文："Bendamustine is a bifunctional mechlorethamine derivative containing a purine-like benzimidazole ring. Mechlorethamine and its derivatives form electrophilic alkyl groups. These groups form covalent bonds with electron-rich nucleophilic moieties, resulting in interstrand DNA crosslinks."（[DailyMed: Vivimusta (bendamustine hydrochloride) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bf0e08b3-50ab-48e0-a52b-89c04787a75f)，版本日期 2026-10-28；查閱日期 2026-11-19）。

被套細胞淋巴瘤屬於成熟 B 細胞腫瘤，與 bendamustine 已有研究的濾泡性淋巴瘤等 B 細胞惡性腫瘤在生物學上相近。更重要的是，bendamustine 加 rituximab (BR) 已是被套細胞淋巴瘤第一線治療的常用骨幹方案，並被用作大型隨機試驗中與 BTK 抑制劑搭配或比較的方案。

## 臨床試驗證據

下表列出最相關的 10 個試驗（多數為 bendamustine 組合方案，非單藥）：

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00991211](https://clinicaltrials.gov/study/NCT00991211) | Phase 3 | 完成 | 549 | 比較 BR 與 R-CHOP 用於晚期惰性淋巴瘤與被套細胞淋巴瘤第一線，主要終點為無惡化存活期（非劣性） |
| [NCT00877006](https://clinicaltrials.gov/study/NCT00877006) | Phase 3 | 完成 | 447 | BRIGHT 試驗：BR 對比 R-CVP 或 R-CHOP，用於惰性 NHL 或被套細胞淋巴瘤第一線 |
| [NCT01776840](https://clinicaltrials.gov/study/NCT01776840) | Phase 3 | 完成 | 523 | 雙盲試驗：ibrutinib 加 BR 用於 65 歲以上新診斷被套細胞淋巴瘤 |
| [NCT02972840](https://clinicaltrials.gov/study/NCT02972840) | Phase 3 | 進行中（不再招募） | 635 | 雙盲試驗：acalabrutinib 加 BR 對比安慰劑加 BR，用於未治療的被套細胞淋巴瘤 |
| [NCT06363994](https://clinicaltrials.gov/study/NCT06363994) | Phase 3 | 招募中 | 476 | orelabrutinib 加 BR 對比 BR，用於初治被套細胞淋巴瘤 |
| [NCT00891839](https://clinicaltrials.gov/study/NCT00891839) | Phase 2 | 完成 | 45 | BR 用於復發/難治性被套細胞淋巴瘤的療效與安全性 |
| [NCT03834688](https://clinicaltrials.gov/study/NCT03834688) | Phase 2 | 完成 | 33 | venetoclax 加 BR 用於 60 歲以上未治療被套細胞淋巴瘤 |
| [NCT04115631](https://clinicaltrials.gov/study/NCT04115631) | Phase 2 | 進行中（不再招募） | 360 | 隨機三組比較 BR/高劑量 cytarabine 與 acalabrutinib 組合，用於 70 歲以下未治療被套細胞淋巴瘤 |
| [NCT00992134](https://clinicaltrials.gov/study/NCT00992134) | Phase 2 | 完成 | 41 | R-BAC（rituximab、bendamustine、cytarabine）用於不適合強化治療的被套細胞淋巴瘤 |
| [NCT01737177](https://clinicaltrials.gov/study/NCT01737177) | Phase 2 | 完成 | 42 | bendamustine、lenalidomide 與 rituximab 用於首次復發/難治性被套細胞淋巴瘤 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [23433739](https://pubmed.ncbi.nlm.nih.gov/23433739/) | 2013 | RCT | Lancet | Phase 3 非劣性試驗：BR 對比 R-CHOP 用於惰性與被套細胞淋巴瘤第一線 |
| [35657079](https://pubmed.ncbi.nlm.nih.gov/35657079/) | 2022 | RCT | N Engl J Med | ibrutinib 加 BR 用於未治療被套細胞淋巴瘤 |
| [40311141](https://pubmed.ncbi.nlm.nih.gov/40311141/) | 2025 | RCT | J Clin Oncol | acalabrutinib 加 BR 用於未治療被套細胞淋巴瘤 |
| [41052510](https://pubmed.ncbi.nlm.nih.gov/41052510/) | 2025 | RCT | Lancet | ENRICH：ibrutinib 加 rituximab 對比免疫化療（含 BR）用於 60 歲以上初治被套細胞淋巴瘤 |
| [32985902](https://pubmed.ncbi.nlm.nih.gov/32985902/) | 2021 | RCT（試驗設計） | Future Oncol | Phase 3 設計：zanubrutinib 加 rituximab 對比 BR |
| [30811293](https://pubmed.ncbi.nlm.nih.gov/30811293/) | 2019 | 長期追蹤 | J Clin Oncol | BRIGHT 試驗 5 年追蹤結果 |
| [24591201](https://pubmed.ncbi.nlm.nih.gov/24591201/) | 2014 | RCT | Blood | BRIGHT 研究：BR 對比 R-CHOP/R-CVP |
| [32126141](https://pubmed.ncbi.nlm.nih.gov/32126141/) | 2020 | Phase 2 合併分析 | Blood Adv | RB 與 RC 誘導治療用於適合移植的被套細胞淋巴瘤 |
| [41132246](https://pubmed.ncbi.nlm.nih.gov/41132246/) | 2025 | 指引 | HemaSphere | EHA-EU MCL 網絡診療指引 |
| [26755518](https://pubmed.ncbi.nlm.nih.gov/26755518/) | 2016 | Review | J Clin Oncol | 被套細胞淋巴瘤綜述，提及 bendamustine 在年長患者的角色 |

<!-- review:begin hk-lt-20261225-bendamustine-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Bendamustine 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01724021](https://clinicaltrials.gov/study/NCT01724021) | A Study of Participant Preference With Subcutaneous Versus Intravenous MabThera/Rituxan in Participants With CD20+ Diffuse Large B-Cell Lymphoma or CD… | Phase 3 | Completed | 743 | Hong Kong | 2012-12 – 2015-01 |
| [NCT02972840](https://clinicaltrials.gov/study/NCT02972840) | A Study of BR Alone Versus in Combination With Acalabrutinib in Subjects With Previously Untreated MCL | Phase 3 | Active Not Recruiting | 635 | Research Site | 2017-04-05 – 2027-02-15 |
| [NCT02626455](https://clinicaltrials.gov/study/NCT02626455) | Study of Copanlisib in Combination With Standard Immunochemotherapy in Relapsed Indolent Non-Hodgkin's Lymphoma (iNHL) | Phase 3 | Terminated | 551 | Prince of Wales Hospital | 2016-01-06 – 2023-11-10 |
| [NCT01077518](https://clinicaltrials.gov/study/NCT01077518) | Ofatumumab Bendamustine Combination Compared With Bendamustine Monotherapy in Indolent B-cell NHL Unresponsive to Rituxtherapy | Phase 3 | Terminated | 346 | Novartis Investigative Site | 2010-08-26 – 2018-12-26 |
| [NCT02970318](https://clinicaltrials.gov/study/NCT02970318) | A Study of Acalabrutinib vs Investigator's Choice of Idelalisib Plus Rituximab or Bendamustine Plus Rituximab in R/R CLL | Phase 3 | Active Not Recruiting | 310 | Research Site | 2017-02-02 – 2027-10-01 |
| [NCT05624554](https://clinicaltrials.gov/study/NCT05624554) | A Study of Nemtabrutinib vs Chemoimmunotherapy for Participants With Previously Untreated Chronic Lymphocytic Leukemia/Small Lymphocytic Lymphoma (CLL… | Phase 3 | Active Not Recruiting | 300 | Queen Mary Hospital ( Site 2500) | 2023-03-16 – 2031-03-17 |
| [NCT05139017](https://clinicaltrials.gov/study/NCT05139017) | A Study of Zilovertamab Vedotin (MK-2140) in Combination With Standard of Care in Participants With Relapsed or Refractory Diffuse Large B-Cell Lympho… | Phase 2/3 | Recruiting | 290 | Queen Mary Hospital ( Site 3100) · Princess Margaret Hospital ( Site 3101) | 2022-01-14 – 2027-09-24 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 7 項，表中列出 7 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-bendamustine-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66431 | ORIMUST POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 100MG | 單一成分 | ORIENT EUROPHARMA CO. LTD | 有效 |
| HK-59067 | TREANDA FOR INJ 100MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-66891 | BENDAMUSTINE HYDROCHLORIDE POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 100M… | 單一成分 | FRESENIUS KABI HONG KONG LIMITED | 有效 |
| HK-66343 | BEMUNAT 100 POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 100MG | 單一成分 | I & C (HONG KONG) LIMITED | 有效 |
| HK-62300 | TREANDA FOR INJECTION 25MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |

上表列出其中 5 張（共 9 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-bendamustine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Bendamustine 在資料中有 9 項註冊，其中 9 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | bendamustine hydrochloride | 9 |
| 註冊證持有商 | ORIENT EUROPHARMA CO. LTD | 2 |
| 註冊證持有商 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITED | 2 |
| 註冊證持有商 | ADVAGEN (H.K.) LIMITED | 2 |
| 註冊證持有商 | FRESENIUS KABI HONG KONG LIMITED | 1 |
| 註冊證持有商 | I & C (HONG KONG) LIMITED | 1 |
| 註冊證持有商 | 其餘 1 項 | 1 |
| 製劑類別 | 單一成分 | 9 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 9 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-bendamustine-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（烷化劑） |
| 骨髓抑制風險 | 高（相關資料列出血小板低下、嗜中性白血球低下、貧血等相關風險） |
| 致吐性分級 | 中度 |
| 監測項目 | CBC（含分類與血小板）、肝腎功能 |
| 處置防護 | 需依細胞毒性藥物處置規範操作 |

骨髓抑制與致吐性分級為依藥物類別所作的判斷，詳細內容請參考原廠仿單的警語與注意事項。

## 安全性考量

- **藥物交互作用**：本報告整理的資料共有 100 筆交互作用紀錄，列出的主要項目包括：
  - 重大 (Major)：Deferiprone、Samarium (153Sm) lexidronam
  - 中度 (Moderate)：Omeprazole、Esomeprazole、Cimetidine、Mercaptopurine、Ticlopidine、Chloramphenicol 等
- **需留意的相關疾病／狀況**：資料顯示肝衰竭、腎臟疾病、肝病、膽囊疾病、血小板低下、嗜中性白血球低下、顆粒球缺乏症及貧血等狀況需特別留意（此項並非來自仿單文字，僅供參考）。

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 有多項直接研究被套細胞淋巴瘤的已完成 Phase 3 隨機試驗（如 NCT00991211、NCT00877006、NCT01776840），並有 Lancet、NEJM 等期刊的 RCT 文獻，BR 方案已是該疾病第一線常用骨幹。
- 但 bendamustine 骨髓抑制與感染風險高，且香港仿單的警語與禁忌資料尚缺。

**若要推進需要：**
- 取得並解析香港衛生署核准仿單（核准適應症、警語、禁忌症）
- 補充詳細的作用機轉資料
- 建立血球計數監測、感染預防與特定族群（腎、肝功能不全者）的用藥計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Vivimusta (bendamustine hydrochloride) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bf0e08b3-50ab-48e0-a52b-89c04787a75f) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 9 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 7 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

