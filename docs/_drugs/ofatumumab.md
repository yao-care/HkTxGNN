---
layout: default
title: Ofatumumab
parent: 高證據等級 (L1-L2)
nav_order: 637
evidence_level: L2
indication_count: 4
monitor_inn: "OFATUMUMAB"
predicted_indications: ["follicular lymphoma", "metastatic neoplasm", "malignant spiradenoma", "Langerhans cell histiocytosis"]
last_modified_at: 2026-11-24
description: "Ofatumumab：預測新適應症為濾泡性淋巴瘤 (Follicular Lymphoma)（證據等級 L2）。原適應症：知識圖譜中記錄為急性淋巴芽細胞白血病、Richter 症候群"
---

# Ofatumumab
{: .fs-9 }

證據等級: **L2** | 預測適應症: **4** 個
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

## Ofatumumab：從急性淋巴芽細胞白血病到濾泡性淋巴瘤
{: .text-alpha }

## 一句話總結

Ofatumumab 是一種完全人源化的抗 CD20 單株抗體，知識圖譜中記錄的原適應症為急性淋巴芽細胞白血病與 Richter 症候群。
TxGNN 模型預測它可能對**濾泡性淋巴瘤 (Follicular Lymphoma)** 有效，
目前有 **11 個臨床試驗**（本報告列出其中 10 個）和 **20 篇文獻**（本報告列出其中 10 篇）支持這個方向。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜中記錄為急性淋巴芽細胞白血病、Richter 症候群（香港許可證未載明核准適應症文字，無法以許可證確認） |
| 預測新適應症 | 濾泡性淋巴瘤 (Follicular Lymphoma) |
| TxGNN 預測分數 | 0.9970 |
| 證據等級 | L2 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Proceed with Guardrails |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ofatumumab 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Ofatumumab在多發性硬化症中發揮治療作用的確切機轉尚不明確，但推測涉及與CD20結合，CD20為存在於前B淋巴球及成熟B淋巴球上的細胞表面抗原。Ofatumumab與B淋巴球細胞表面結合後，會導致抗體依賴性細胞溶解及補體介導的溶解。」英文原文："The precise mechanism by which ofatumumab exerts its therapeutic effects in multiple sclerosis is unknown, but is presumed to involve binding to CD20, a cell surface antigen present on pre-B and mature B lymphocytes. Following cell surface binding to B lymphocytes, ofatumumab results in antibody-dependent cellular cytolysis and complement-mediated lysis."（[DailyMed: Kesimpta (ofatumumab) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6a8a3f53-2062-48ff-9dbe-b939df133ca3)，版本日期 2026-04-01；查閱日期 2026-11-19）。根據已知的藥物類別，Ofatumumab 是結合 CD20 分子的單株抗體，可透過補體依賴性細胞毒殺（CDC）與抗體依賴性細胞媒介毒殺（ADCC）清除 B 細胞。以下機轉推論來自抗 CD20 抗體的已知特性，而非本次資料中的機轉紀錄。

濾泡性淋巴瘤是 CD20 陽性的 B 細胞惡性腫瘤，與知識圖譜中記錄的 B 細胞來源血液腫瘤共享相同的標靶生物學，因此 TxGNN 給出高分在機轉上說得通。

此外，已有直接針對濾泡性淋巴瘤的臨床研究：在對 rituximab 難治的濾泡性淋巴瘤中，單藥 Ofatumumab 的整體反應率僅約 10–13%，療效有限；在未經治療的族群中則有與化療或單藥併用的 Phase 2 資料。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT01077518](https://clinicaltrials.gov/study/NCT01077518) | Phase 3 | 提前終止 | 346 | Ofatumumab＋Bendamustine 對比 Bendamustine 單藥，用於對 rituximab 無反應的惰性 B 細胞 NHL |
| [NCT01286272](https://clinicaltrials.gov/study/NCT01286272) | Phase 2 | 完成 | 135 | 隨機試驗：Ofatumumab＋Bendamustine 加或不加 Bortezomib，用於未治療濾泡性淋巴瘤 |
| [NCT00394836](https://clinicaltrials.gov/study/NCT00394836) | Phase 2 | 完成 | 116 | 單臂試驗：Ofatumumab 用於 rituximab 難治的濾泡性淋巴瘤 |
| [NCT02710643](https://clinicaltrials.gov/study/NCT02710643) | Phase 2 | 完成 | 110 | MIRO 研究：早期濾泡性淋巴瘤局部放療，加或不加 Ofatumumab |
| [NCT00823719](https://clinicaltrials.gov/study/NCT00823719) | Phase 2 | 完成 | 61 | Ofatumumab 併用 ICE 或 DHAP 化療，用於復發或難治性 DLBCL（移植前） |
| [NCT00494780](https://clinicaltrials.gov/study/NCT00494780) | Phase 2 | 完成 | 59 | 兩種劑量 Ofatumumab 併用 CHOP，用於未治療濾泡性淋巴瘤 |
| [NCT01190449](https://clinicaltrials.gov/study/NCT01190449) | Phase 2 | 完成 | 51 | CALGB 試驗：Ofatumumab 用於未治療濾泡性 NHL |
| [NCT01239394](https://clinicaltrials.gov/study/NCT01239394) | Phase 2 | 完成 | 43 | Ofatumumab 作為惰性 B 細胞淋巴瘤的初始全身治療 |
| [NCT00742144](https://clinicaltrials.gov/study/NCT00742144) | Phase 1 | 完成 | 6 | 日本濾泡性淋巴瘤或 CLL 患者的安全性與藥動學 |
| [NCT01119794](https://clinicaltrials.gov/study/NCT01119794) | Phase 2 | 終止 | 10 | Ofatumumab＋Bortezomib 用於復發或難治性低惡性度 NHL；樣本過少 |

另有數個試驗（如 NCT01397591 終止、僅 3 人；NCT01263418 撤回、0 人）因未取得有效資料，未列入。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [31174236](https://pubmed.ncbi.nlm.nih.gov/31174236/) | 2019 | RCT (Phase 2) | Cancer | CALGB 50904：Ofatumumab＋Bendamustine 加或不加 Bortezomib，用於未治療高風險濾泡性淋巴瘤 |
| [22389254](https://pubmed.ncbi.nlm.nih.gov/22389254/) | 2012 | Phase 2 | Blood | 單藥 Ofatumumab 用於 rituximab 難治濾泡性淋巴瘤（n=116），整體反應率約 10–13% |
| [22409295](https://pubmed.ncbi.nlm.nih.gov/22409295/) | 2012 | Phase 2 | Br J Haematol | Ofatumumab＋CHOP 用於未治療濾泡性淋巴瘤（n=59） |
| [30723894](https://pubmed.ncbi.nlm.nih.gov/30723894/) | 2019 | Phase 2 | Br J Haematol | CALGB 50901：單藥 Ofatumumab 用於未治療低/中風險濾泡性淋巴瘤 |
| [38937025](https://pubmed.ncbi.nlm.nih.gov/38937025/) | 2024 | Phase 2 | Lancet Haematol | FIL MIRO：早期濾泡性淋巴瘤局部放療搭配微量殘存病灶導向的免疫治療 |
| [18390837](https://pubmed.ncbi.nlm.nih.gov/18390837/) | 2008 | Phase 1/2 | Blood | Ofatumumab 首次用於復發或難治性濾泡性淋巴瘤 |
| [26043777](https://pubmed.ncbi.nlm.nih.gov/26043777/) | 2015 | Review | Expert Opin Biol Ther | Ofatumumab 於 CD20 B 細胞非何杰金氏淋巴瘤的活性回顧 |
| [29934061](https://pubmed.ncbi.nlm.nih.gov/29934061/) | 2018 | Review | Clin Lymphoma Myeloma Leuk | 抗 CD20 抗體合併療法於復發或難治性 CLL、DLBCL、濾泡性淋巴瘤的證據回顧 |
| [35663281](https://pubmed.ncbi.nlm.nih.gov/35663281/) | 2022 | Review | Leuk Res Rep | 惰性非何杰金氏淋巴瘤的免疫治療 |
| [22830942](https://pubmed.ncbi.nlm.nih.gov/22830942/) | 2012 | Review | Ann N Y Acad Sci | Ofatumumab 作為首個人源抗 CD20 單株抗體的回顧 |

<!-- review:begin hk-lt-20261225-ofatumumab-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Ofatumumab 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01077518](https://clinicaltrials.gov/study/NCT01077518) | Ofatumumab Bendamustine Combination Compared With Bendamustine Monotherapy in Indolent B-cell NHL Unresponsive to Rituxtherapy | Phase 3 | Terminated | 346 | Novartis Investigative Site | 2010-08-26 – 2018-12-26 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-ofatumumab-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-67210 | KESIMPTA SOLUTION FOR INJECTION IN PRE-FILLED PEN 20MG/0.4ML | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |

<!-- licenses:end -->

此為香港唯一一張 Ofatumumab 單方許可證（製造商：NOVARTIS PHARMACEUTICALS (HK) LIMITED），目前資料未載明其核准適應症，因此不能據此認定濾泡性淋巴瘤或原適應症已在香港核准。

<!-- review:begin hk-lf-20261225-ofatumumab-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Ofatumumab 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | Ofatumumab | 1 |
| 註冊證持有商 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-ofatumumab-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（抗 CD20 單株抗體），非傳統細胞毒性化療藥物 |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單的警語與注意事項 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

## 安全性考量

- **藥物交互作用**：資料庫共記錄 80 筆交互作用，以下為部分例子：
  - 嚴重（Major）：Deferiprone、Samarium (153Sm) lexidronam、Adalimumab、Baricitinib、Certolizumab pegol、Cladribine、Clozapine
  - 中度（Moderate）：Alemtuzumab、Azathioprine、Chloramphenicol、Zidovudine、Anakinra、Canakinumab、Roflumilast，以及數種疫苗（如破傷風類毒素、炭疽疫苗、霍亂活疫苗）

  多數與免疫抑制或骨髓抑制的疊加效應有關，併用前應由臨床藥師評估。

警語與禁忌症資料目前缺乏，請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 已有多個直接針對濾泡性淋巴瘤的 Phase 2 試驗（含隨機試驗與已發表報告），機轉上也合理。但現有證據以 Phase 2 為主；唯一的 Phase 3 試驗（NCT01077518）提前終止，且目前沒有可確認的已完成 Phase 3 結果，證據等級故定為 L2。
- 在 rituximab 難治族群中單藥反應率偏低，且香港許可證未載明相關適應症，需設定使用邊界。

**若要推進需要：**
- 取得香港仿單，確認核准適應症、警語與禁忌症
- 取得 NCT01077518 的結果與終止原因，釐清 Phase 3 證據
- 補充作用機轉的正式資料
- 與現行標準治療（如 rituximab、obinutuzumab）做定位比較
- 建立感染（含 B 型肝炎再活化）與免疫抑制相關的監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Kesimpta (ofatumumab) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6a8a3f53-2062-48ff-9dbe-b939df133ca3) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

