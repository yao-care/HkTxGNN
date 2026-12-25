---
layout: default
title: Quetiapine
parent: 僅模型預測 (L5)
nav_order: 749
evidence_level: L5
indication_count: 10
monitor_inn: "QUETIAPINE"
predicted_indications: ["retinal dystrophy with or without extraocular anomalies", "congenital disorder of glycosylation with defective fucosylation", "hydranencephaly (disease)", "distal 17p13.3 microdeletion syndrome", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "myopia X-linked", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "trichotillomania", "syndromic myopia", "myopia 26, X-linked, female-limited"]
last_modified_at: 2026-11-24
description: "Quetiapine：預測新適應症為Retinal dystrophy with or without extraocular anomalies（證據等級 L5）。香港藥劑製品註冊：59 張（有效 59 張）"
---

# Quetiapine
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

## Quetiapine: Retinal dystrophy with or without extraocular anomalies
{: .text-alpha }

## 一句話總結

Quetiapine 是一種非典型抗精神病藥，知識圖譜中記錄的原適應症為雙相情緒障礙與思覺失調症。
TxGNN 模型排名第一的預測是「視網膜失養症」，但該預測缺乏任何證據支持。本報告改以唯一有文獻佐證的預測 **拔毛症 (Trichotillomania)**（排名第 8）作為評估重點。
目前**無臨床試驗**，僅有 **6 篇文獻**（以病例報告與回顧為主，且部分文獻與拔毛症的關聯有限），證據偏弱。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Retinal dystrophy with or without extraocular anomalies |
| TxGNN 預測分數 | 0.9957 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 59 張／共 59 張） |
| 許可證數 | 59 張（有效 59 張） |
| 核准張數 | 見上列「許可證數」（皆為單一成分） |
| 建議決策 | Hold |

<!-- review:begin hk-lic-20261117-quetiapine-1 -->

> **查核更正（2026-11-24）**：原文為「核准張數／至少 20 張（清單可能不完整）」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-quetiapine-1 -->

**關於證據等級的說明：** 現有文獻中有直接討論 quetiapine 用於拔毛症的病例報告與病例系列，但均非對照試驗。依本報告的判定原則，這類資料強度不足以支持較高等級，故保守評為 L5，僅視為值得探究的研究問題。

**關於排名第一的預測：** 排名前 10 的預測中，除拔毛症外，其餘 9 項（如視網膜失養症、醣基化先天異常、無腦回畸形等）皆無臨床試驗或文獻支持，機轉上也無合理連結，均建議 Hold。

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Quetiapine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Quetiapine在所列適應症中的作用機轉尚不清楚。然而，quetiapine在這些適應症中的療效可能是透過合併拮抗第2型多巴胺（D 2 ）及第2A型血清素（5HT 2A ）受體所介導。」英文原文："The mechanism of action of quetiapine in the listed indications is unclear. However, the efficacy of quetiapine in these indications could be mediated through a combination of dopamine type 2 (D 2 ) and serotonin type 2A (5HT 2A ) antagonism."（[DailyMed: Quetiapine Extended Release (quetiapine) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6953175c-78ec-442c-b91d-97dfb57db933)，版本日期 2026-10-08；查閱日期 2026-11-19）。一般而言，quetiapine 是非典型抗精神病藥，已知會拮抗血清素 5-HT2A 與多巴胺 D2 受體。

拔毛症屬於強迫症譜系的身體聚焦重複行為。多巴胺與血清素失調被認為與這類行為有關，非典型抗精神病藥有時被用作輔助治療，因此在機轉上有一定合理性。

不過需謹慎：文獻也指出，抗精神病藥（包括 quetiapine）可能誘發或加重強迫症狀。因此方向並非單向有利，需要對照研究才能釐清。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [12405081](https://pubmed.ncbi.nlm.nih.gov/12405081/) | 2002 | 回顧／病例報告 | Psychiatry | 回顧拔毛症的藥物治療，並報告一名 33 歲女性患者使用 quetiapine 後臨床反應良好 |
| [19142421](https://pubmed.ncbi.nlm.nih.gov/19142421/) | 2008 | 病例報告／系列 | Rev Bras Psiquiatr | 探討 quetiapine 治療拔毛症（無摘要可供詳述） |
| [38797877](https://pubmed.ncbi.nlm.nih.gov/38797877/) | 2025 | 回顧 | Int J Dermatol | 拔毛症藥物治療的大型回顧，指出目前缺乏治療指引 |
| [11212595](https://pubmed.ncbi.nlm.nih.gov/11212595/) | 2001 | 病例報告與回顧 | J Psychiatry Neurosci | quetiapine 在一名合併強迫症與拔毛症的患者中加重強迫症狀，屬不利訊號 |
| [20833945](https://pubmed.ncbi.nlm.nih.gov/20833945/) | 2010 | 病例報告與文獻回顧 | Psychosomatics | 復發性 Rapunzel 症候群與拔毛症的處置 |
| [27840761](https://pubmed.ncbi.nlm.nih.gov/27840761/) | 2016 | 病例報告 | Case Rep Psychiatry | 拔毛症作為失智症的表現，與 quetiapine 的關聯有限 |

---

<!-- review:begin hk-lt-20261225-quetiapine-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Quetiapine 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00334035](https://clinicaltrials.gov/study/NCT00334035) | Antipsychotic Therapy and First Episode | Phase 4 | Completed | 169 | Research Site | 2003-08 – 2007-06 |
| [NCT00640601](https://clinicaltrials.gov/study/NCT00640601) | Study Evaluating the Clinical Benefit of SEROQUEL XR in Subjects With Schizophrenia | Phase 3 | Completed | 331 | Research Site | 2008-03 – 2010-07 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-quetiapine-1 -->

## 香港上市資訊

香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，以下列出部分主要許可證，且記錄中未提供劑型與核准適應症文字。

<!-- review:begin hk-lic-20261117-quetiapine-2 -->

> **查核更正（2026-11-24）**：原文為「香港許可證清單可能不完整，以下列出 5 張主要許可證，且記錄中未提供劑型與核准適應症文字。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證皆為單一成分，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-quetiapine-2 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-52580 | SEROQUEL TAB 300MG | 單一成分 | LUYE PHARMA HONG KONG LIMITED | 有效 |
| HK-58348 | SEROQUEL XR EXTENDED RELEASE TAB 150MG | 單一成分 | LUYE PHARMA HONG KONG LIMITED | 有效 |
| HK-58567 | QUETIAPINE-TEVA TAB 25MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-57438 | PMS-QUETIAPINE TAB 150MG | 單一成分 | TRENTON-BOMA LTD | 有效 |
| HK-65854 | QUETIAPINE TABLETS 100MG | 單一成分 | CONTROLLED MEDICATIONS LIMITED | 有效 |

上表列出其中 5 張（共 59 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-quetiapine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Quetiapine 在資料中有 59 項註冊，其中 59 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | quetiapine (as fumarate) | 59 |
| 註冊證持有商 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITED | 9 |
| 註冊證持有商 | LUYE PHARMA HONG KONG LIMITED | 9 |
| 註冊證持有商 | TRENTON-BOMA LTD | 6 |
| 註冊證持有商 | SB PHARMA LIMITED | 5 |
| 註冊證持有商 | I & C (HONG KONG) LIMITED | 4 |
| 註冊證持有商 | 其餘 8 項 | 26 |
| 製劑類別 | 單一成分 | 59 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 59 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-quetiapine-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關係**（非仿單文字）：高血壓、直立性低血壓、長 QT 症候群、尖端扭轉型心律不整、癲癇、肝病、糖尿病、糖尿病酮酸中毒、高血脂、肥胖、嗜中性白血球低下、顆粒球缺乏症、甲狀腺功能低下、心肌梗塞等。
- **藥物交互作用**：資料庫共記錄 100 項。
  - 較高風險（Major）：Bupropion、Morphine。
  - 中度風險（Moderate）：降血糖藥（Metformin、Pioglitazone、Acarbose、Alogliptin、Canagliflozin、Chlorpropamide、Albiglutide）、抗膽鹼藥（Atropine、Hyoscyamine、Glycopyrronium、Clidinium）、Epinephrine、Dexamethasone、Famotidine、Aprepitant 等。

仿單的警語與禁忌症資料尚未取得，完整安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 拔毛症雖有若干病例報告支持，但無任何臨床試驗，證據等級僅為 L5，且有文獻提示 quetiapine 可能加重強迫症狀。
- 拔毛症屬良性風險的疾病，而 quetiapine 有代謝、鎮靜、QT 延長等風險，且藥物交互作用多，風險效益比尚不明確。
- 其餘 9 項預測皆無證據支持，不建議推進。

**若要推進需要：**
- 取得 quetiapine 作用機轉的詳細資料。
- 取得香港仿單的警語與禁忌症資料。
- 設計小規模隨機對照試驗，並與已有證據的標準治療（如行為療法、N-乙醯半胱胺酸等）比較。
- 擬定代謝、心電圖（QT）與血球監測計畫。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「&#124; 核准張數 &#124; 至少 20 張（清單可能不完整） &#124;」→「&#124; 核准張數 &#124; 見上列「許可證數」（皆為單一成分） &#124;」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-24 | 「香港許可證清單可能不完整，以下列出 5 張主要許可證，且記錄中未提供劑型與核准適」→「香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Quetiapine Extended Release (quetiapine) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6953175c-78ec-442c-b91d-97dfb57db933) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 59 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

