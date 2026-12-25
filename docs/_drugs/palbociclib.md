---
layout: default
title: Palbociclib
parent: 僅模型預測 (L5)
nav_order: 657
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "Palbociclib"
predicted_indications: ["hyperthyroidism", "rheumatoid arthritis", "thrombotic disease", "resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta"]
description: "Palbociclib：預測新適應症為Hyperthyroidism（證據等級 L5）。香港藥劑製品註冊：6 張（有效 3 張）"
---

# Palbociclib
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

## Palbociclib: Hyperthyroidism
{: .text-alpha }

> 預測排名第 1 的是甲狀腺功能亢進，但其證據僅有模型預測。

## 一句話總結

Palbociclib 是 CDK4/6 抑制劑，在香港已有上市許可證，但本次資料未列出核准適應症。
目前有 **4 個臨床試驗**和 **20 篇文獻**支持這個方向，但文獻以前臨床研究為主，試驗均為早期階段。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Hyperthyroidism |
| TxGNN 預測分數 | 0.9944 |
| 證據等級 | L5（有早期臨床試驗與大量前臨床研究，但無已完成的 Phase 2/3 RCT；依系統判定為 L3） |
| 香港上市 | 上市中（有效許可證 3 張／共 6 張） |
| 許可證數 | 6 張（有效 3 張） |
| 建議決策 | Hold（列為研究問題，待更多臨床資料） |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Palbociclib 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Palbociclib 是細胞週期蛋白依賴性激酶（CDK）4 及 6 的抑制劑。細胞週期蛋白 D1 及 CDK4/6 位於導致細胞增殖的訊息傳遞路徑下游。在體外試驗中，palbociclib 透過阻斷細胞週期由 G1 期進入 S 期，減少雌激素受體（ER）陽性乳癌細胞株的細胞增殖。」英文原文："Palbociclib is an inhibitor of cyclin-dependent kinases (CDK) 4 and 6. Cyclin D1 and CDK4/6 are downstream of signaling pathways which lead to cellular proliferation. In vitro, palbociclib reduced cellular proliferation of estrogen receptor (ER)-positive breast cancer cell lines by blocking progression of the cell from G1 into S phase of the cell cycle."（[DailyMed: Ibrance (palbociclib) prescribing information, U.S. Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89a142d5-7e61-48bf-9e77-e2cd124c4792)，版本日期 2026-07-06；查閱日期 2026-11-19）。Palbociclib 屬於 CDK4/6 抑制劑，透過阻斷細胞週期 G1 到 S 期的進展來抑制腫瘤細胞增殖。

因此從機轉上看，抑制 CDK4/6 有合理的生物學基礎。

前臨床研究顯示，palbociclib 與 venetoclax 加 azacitidine 合併使用有協同作用，並可克服 venetoclax 的抗藥性；與 LSD1 或 menin 抑制劑合併也有相似發現。另有一篇個案報告描述 palbociclib 合併 venetoclax 與 azacitidine 用於難治/復發的治療相關 AML。不過有文獻指出，CDK4/6 抑制劑單藥的臨床試驗結果並不理想，合併治療才是較有希望的方向。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT02310243](https://clinicaltrials.gov/study/NCT02310243) | Phase 1/2 | 未知 | 50 | Palbociclib 用於 MLL 重排的急性白血病，尚無結果 |
| [NCT03132454](https://clinicaltrials.gov/study/NCT03132454) | Phase 1 | 進行中（不再招募） | 32 | Palbociclib 單用或合併 sorafenib、decitabine、dexamethasone 用於復發/難治性白血病 |
| [NCT05627232](https://clinicaltrials.gov/study/NCT05627232) | Phase 1 | 招募中 | 24 | Tazemetostat 合併 CPX-351，及 palbociclib 前處理後接 CPX-351，用於復發/難治性 AML |
| [NCT03878524](https://clinicaltrials.gov/study/NCT03878524) | Phase 1 | 已終止 | 2 | 精準腫瘤學試驗，非白血病專屬，僅收 2 人，資訊價值低 |

## 文獻證據

資料中未見 RCT。以下為較相關的前臨床研究、個案報告與綜述。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [38430306](https://pubmed.ncbi.nlm.nih.gov/38430306/) | 2024 | 個案報告 | Cancer Chemother Pharmacol | Palbociclib 合併 venetoclax 與 azacitidine 用於難治/復發的治療相關 AML |
| [41468895](https://pubmed.ncbi.nlm.nih.gov/41468895/) | 2026 | 前臨床 | Cell Rep Med | Palbociclib 合併 venetoclax 可克服 venetoclax 抗藥性 |
| [36076608](https://pubmed.ncbi.nlm.nih.gov/36076608/) | 2022 | 前臨床 | Biomed Pharmacother | Palbociclib 增強 venetoclax 加 azacitidine 的抗 AML 活性 |
| [38890447](https://pubmed.ncbi.nlm.nih.gov/38890447/) | 2024 | 前臨床 | Leukemia | Menin 抑制劑合併激酶抑制劑對 NUP98 易位白血病有效 |
| [40883610](https://pubmed.ncbi.nlm.nih.gov/40883610/) | 2025 | 前臨床 | EMBO Mol Med | 同時抑制 CDK6 與 LSD1 具協同作用，可克服 AML 分化阻斷 |
| [42312423](https://pubmed.ncbi.nlm.nih.gov/42312423/) | 2026 | 前臨床 | Haematologica | 同時抑制 CDK2 與 CDK4/6 增強抗白血病活性；CDK4/6 抑制劑單藥臨床試驗結果令人失望 |
| [40755307](https://pubmed.ncbi.nlm.nih.gov/40755307/) | 2025 | 研究 | Br J Haematol | CDK4/6 抑制劑與 ATRA 在非 APL AML 中可能具協同作用 |
| [32260549](https://pubmed.ncbi.nlm.nih.gov/32260549/) | 2020 | 綜述 | Int J Mol Sci | CDK6 抑制作為 AML 治療的新策略 |
| [36400926](https://pubmed.ncbi.nlm.nih.gov/36400926/) | 2023 | 綜述 | Leukemia | 針對細胞週期與細胞凋亡以克服 AML 化療抗藥性 |
| [25914884](https://pubmed.ncbi.nlm.nih.gov/25914884/) | 2015 | 綜述 | Front Cell Dev Biol | 血液惡性腫瘤中細胞週期調節因子的標靶治療 |

<!-- review:begin hk-lt-20261225-palbociclib-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Palbociclib 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT06065748](https://clinicaltrials.gov/study/NCT06065748) | A Study to Evaluate Efficacy and Safety of Giredestrant Compared With Fulvestrant (Plus a CDK4/6 Inhibitor), in Participants With ER-Positive, HER2-Ne… | Phase 3 | Active Not Recruiting | 1050 | Queen Mary Hospital | 2023-12-11 – 2029-02-12 |
| [NCT04546009](https://clinicaltrials.gov/study/NCT04546009) | A Study Evaluating the Efficacy and Safety of Giredestrant Combined With Palbociclib Compared With Letrozole Combined With Palbociclib in Participants… | Phase 3 | Active Not Recruiting | 992 | Pamela Youde Nethersole Eastern Hospital · Princess Margaret Hospital · Queen Mary Hospital | 2020-10-09 – 2028-07-28 |
| [NCT06380751](https://clinicaltrials.gov/study/NCT06380751) | Saruparib (AZD5305) Plus Camizestrant or Plus Endocrine Therapy, Compared With CDK4/6 Inhibitor Plus Endocrine Therapy or Plus Camizestrant in HR-Posi… | Phase 3 | Recruiting | 788 | Research Site | 2024-08-01 – 2031-12-30 |
| [NCT02297438](https://clinicaltrials.gov/study/NCT02297438) | A Study Of Palbociclib (PD-0332991) + Letrozole VS. Placebo+ Letrozole For 1st Line Treatment Of Asian Postmenopausal Women With ER+/HER2- Advanced Br… | Phase 3 | Completed | 340 | Department of Clinical Oncology · Queen Mary Hospital | 2015-03-23 – 2025-02-24 |
| [NCT04191499](https://clinicaltrials.gov/study/NCT04191499) | A Study Evaluating the Efficacy and Safety of Inavolisib + Palbociclib + Fulvestrant vs Placebo + Palbociclib + Fulvestrant in Participants With PIK3C… | Phase 2/3 | Active Not Recruiting | 325 | Queen Mary Hospital | 2020-01-29 – 2027-11-15 |
| [NCT03969121](https://clinicaltrials.gov/study/NCT03969121) | Neoadjuvant Hormonal Therapy Plus Palbociclib in Operable, Hormone Sensitive and HER2-Negative Primary Breast Cancer | Phase 3 | Completed | 141 | UNIMED Medical Institute | 2019-07-16 – 2021-12-23 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 6 項，表中列出 6 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-palbociclib-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-64836 | IBRANCE CAPSULES 125MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 已註銷 |
| HK-64837 | IBRANCE CAPSULES 100MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 已註銷 |
| HK-64838 | IBRANCE CAPSULES 75MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 已註銷 |
| HK-66989 | IBRANCE TABLETS 100MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-66990 | IBRANCE TABLETS 125MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 6 張）。

<!-- licenses:end -->

另有 HK-66991（IBRANCE TABLETS 75MG），均為 PFIZER CORPORATION HONG KONG LIMITED 持有的單方許可證，各許可證狀態見上表（張數見本頁快速總覽與「香港上市資訊」的許可證表）。

<!-- review:begin hk-lic-20261117-palbociclib-1 -->

> **查核更正（2026-12-01）**：原文為「共 6 張，均為 PFIZER CORPORATION HONG KONG LIMITED 持有的有效單方許可證。」。已更正：HK-64836、HK-64837、HK-64838 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。 2026-12-01 更新：拿掉寫死的許可證張數與狀態字樣，最新情況見本頁快速總覽與許可證表。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-palbociclib-1 -->

<!-- review:begin hk-lf-20261225-palbociclib-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Palbociclib 在資料中有 6 項註冊，其中 3 項仍在現行名單，3 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | palbociclib | 3 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 3 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-palbociclib-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（CDK4/6 抑制劑） |
| 骨髓抑制風險 | 本次資料未提供藥物毒性描述；文獻提到 CDK4/6 抑制劑常見骨髓抑制，需特別留意 |
| 監測項目 | 至少包含全血球計數 (CBC) |

其餘致吐性分級與處置防護，請參考原廠仿單的警語與注意事項。

## 安全性考量

- **藥物交互作用**：本次共查詢到 100 筆交互作用，以下列出部分主要項目：
  - 嚴重 (Major)：Clarithromycin、Cobicistat、Deferiprone、Samarium (153Sm) lexidronam
  - 中度 (Moderate)：Aprepitant、Dexamethasone、Cimetidine、Simvastatin、Cilostazol 等
- **文獻中的安全訊號**：藥物不良反應通報系統 (FAERS) 分析提示 CDK4/6 抑制劑與血栓栓塞、間質性肺病相關。

警語與禁忌症資料缺漏，請參考原廠仿單。

## 其他預測適應症簡述

| 預測適應症 | 分數 | 證據等級 | 評估 |
|-----------|------|---------|------|
| 類風濕性關節炎 | 0.9936 | L4 | 有個案報告與動物模型支持（CDK6 依賴的滑膜纖維母細胞增生），無臨床試驗，可列為研究問題 |
| 血栓性疾病 | 0.9932 | L5 | 文獻顯示血栓是 CDK4/6 抑制劑的不良反應，方向相反，應視為安全疑慮或偽陽性 |

## 結論與下一步

**決策：Hold**

**理由：**
- 文獻也指出 CDK4/6 抑制劑單藥效果有限，後續應以合併療法為重點，並以研究問題的方式持續追蹤。

**若要推進需要：**
- 取得 NCT02310243、NCT03132454、NCT05627232 的療效與安全性結果
- 規劃 palbociclib 合併 venetoclax 加 azacitidine 的前瞻性臨床試驗
- 補充 DrugBank 作用機轉資料，以及香港仿單的警語、禁忌症與核准適應症
- 針對血液毒性與血栓風險制定監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「共 6 張，均為 PFIZER CORPORATION HONG KONG LI」→「均為 PFIZER CORPORATION HONG KON」 | 更正（2026-12-01 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Ibrance (palbociclib) prescribing information, U.S. Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89a142d5-7e61-48bf-9e77-e2cd124c4792) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 6 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

