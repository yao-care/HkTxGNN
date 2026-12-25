---
layout: default
title: Imipramine
parent: 中證據等級 (L3-L4)
nav_order: 464
drugbank_id: DB00458
evidence_level: L3
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "Imipramine"
predicted_indications: ["attention deficit-hyperactivity disorder", "attention deficit hyperactivity disorder, inattentive type", "faciodigitogenital syndrome", "specific developmental disorder", "chondromyxoid fibroma", "benign paroxysmal torticollis of infancy", "obsessive-compulsive disorder"]
description: "Imipramine：預測新適應症為注意力不足過動症 (attention deficit-hyperactivity disorder)（證據等級 L3）。香港藥劑製品註冊：3 張（有效 3 張）"
---

# Imipramine
{: .fs-9 }

證據等級: **L3** | 預測適應症: **7** 個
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

## Imipramine: 注意力不足過動症 (attention deficit-hyperactivity disorder)
{: .text-alpha }

## 一句話總結

Imipramine 是三環抗憂鬱藥，原本用於焦慮症、官能症、輕度憂鬱（dysthymic disorder）及夜尿症。
TxGNN 模型預測它可能對**注意力不足過動症 (Attention Deficit-Hyperactivity Disorder)** 有效，
目前**無臨床試驗登記**，但有 **20 篇相關文獻**（多為回顧性文章與小型臨床研究）支持這個方向。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 注意力不足過動症 (attention deficit-hyperactivity disorder) |
| TxGNN 預測分數 | 0.9990 |
| 證據等級 | L3 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Proceed with Guardrails |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Imipramine 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「imipramine hydrochloride 的作用機轉尚未確知。然而，其主要作用並非經由刺激中樞神經系統。其臨床效果推測係由於阻斷神經末梢對正腎上腺素的回收，從而增強腎上腺素性突觸的作用。」英文原文："The mechanism of action of imipramine hydrochloride, is not definitely known. However, it does not act primarily by stimulation of the central nervous system. The clinical effect is hypothesized as being due to potentiation of adrenergic synapses by blocking uptake of norepinephrine at nerve endings."（[DailyMed: imipramine hydrochloride prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bcd3b62a-88d4-49eb-b0aa-71e28cf40919)，版本日期 2026-11-04；查閱日期 2026-11-19）。根據一般三環抗憂鬱藥的藥理，Imipramine 主要抑制正腎上腺素的突觸前再攝取，對血清素再攝取的抑制作用較弱。

正腎上腺素訊號增強，與 ADHD 非刺激劑藥物 atomoxetine 的藥理基礎相同；Imipramine 的活性代謝物 desipramine 也屬於此類。前額葉的兒茶酚胺訊號，是合理的作用連結。文獻亦指出，Imipramine 可用於對刺激劑反應不佳的 ADHD 兒童，屬二線選擇。

需要注意：以上機轉推論是根據一般三環類藥理，並非來自本藥的完整機轉資料。另外，Imipramine 本身已用於夜尿症，而 ADHD 兒童常伴有夜尿或尿失禁，兩者臨床上有交集。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

下表為與 ADHD 與 Imipramine 最直接相關的文獻（共 20 篇，列出 10 篇）。這批文獻多為回顧或小型研究，且部分摘要缺失或研究設計未能確認。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [34002501](https://pubmed.ncbi.nlm.nih.gov/34002501/) | 2021 | 網絡統合分析 | World Psychiatry | 兒童青少年精神疾患各類介入的傘式回顧；非 Imipramine 專屬 |
| [10790990](https://pubmed.ncbi.nlm.nih.gov/10790990/) | 1999 | Review | Evid Rep Technol Assess | ADHD 藥物與非藥物治療的短期與長期效果及安全性評估 |
| [15794722](https://pubmed.ncbi.nlm.nih.gov/15794722/) | 2005 | Review | Expert Opin Drug Saf | 刺激劑為首選；desipramine、imipramine 等三環類可能有效 |
| [17078784](https://pubmed.ncbi.nlm.nih.gov/17078784/) | 2006 | 臨床研究 | Expert Rev Neurother | 非選擇性正腎上腺素再攝取抑制劑（含 imipramine）可能有效；以 P300 地形圖協助選藥 |
| [9465283](https://pubmed.ncbi.nlm.nih.gov/9465283/) | 1996 | 臨床研究 | Clin EEG | 17 名對 pemoline 反應不佳的兒童接受 imipramine；P300 潛時延長預測反應不佳 |
| [18304665](https://pubmed.ncbi.nlm.nih.gov/18304665/) | 2008 | 臨床研究 | Int J Psychophysiol | 探討 imipramine 對刺激劑無效 ADHD 兒童腦電圖的影響 |
| [6849467](https://pubmed.ncbi.nlm.nih.gov/6849467/) | 1983 | 臨床研究（設計未確認） | Am J Psychiatry | Imipramine 用於注意力不足症（無摘要） |
| [14501767](https://pubmed.ncbi.nlm.nih.gov/14501767/) | 2003 | 臨床研究 | J Urol | ADHD 對尿失禁與夜尿症緩解的影響及處置 |
| [31776871](https://pubmed.ncbi.nlm.nih.gov/31776871/) | 2019 | Review | CNS Drugs | ADHD 用藥的藥動學交互作用概述 |
| [6487858](https://pubmed.ncbi.nlm.nih.gov/6487858/) | 1984 | 實驗研究 | Br J Clin Psychol | 32 名接受 imipramine 或 methylphenidate 的過動兒童之狀態依賴學習實驗 |

<!-- review:begin hk-lt-20261225-imipramine-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Imipramine 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00164775](https://clinicaltrials.gov/study/NCT00164775) | The Efficacy of Imipramine in Treatment of Refractory Functional Dyspepsia | Phase 3 | Completed | 107 | Prince of Wales Hospital | 2005-06 – 2010-08 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-imipramine-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-14678 | APO-IMIPRAMINE TAB 10MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-49257 | IMINE S.C. TAB 25MG | 單一成分 | HITPHARM PHARMACEUTICAL CO LTD | 有效 |
| HK-05077 | IMIPRAMINE TAB 25MG (SYNCO) | 單一成分 | SYNCO (H.K.) LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-imipramine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Imipramine 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | imipramine hydrochloride | 3 |
| 註冊證持有商 | HIND WING CO LTD | 1 |
| 註冊證持有商 | HITPHARM PHARMACEUTICAL CO LTD | 1 |
| 註冊證持有商 | SYNCO (H.K.) LIMITED | 1 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-imipramine-1 -->

## 安全性考量

- **禁忌症（知識圖譜資料，非仿單內容）：** 癲癇、腎臟疾病、肝臟疾病、膽囊疾病、雙相情緒障礙、血小板減少、嗜中性球減少、顆粒球缺乏症、良性攝護腺肥大、物質濫用/依賴、冠狀動脈疾病、中風與腦血管疾病、腦梗塞、腸阻塞（含麻痺性腸阻塞）、高眼壓、閉鎖性青光眼、猝發心臟驟停、心臟傳導疾病、心血管疾病、甲狀腺機能亢進（含 Graves 病）。
- **藥物交互作用（共 100 筆，列出主要者）：**
  - 重度：Epinephrine、Bupropion、Lorcaserin、Potassium citrate、Dolasetron
  - 中度：Famotidine、Cimetidine、Clarithromycin、Morphine、Acetylsalicylic acid、Atropine、Hyoscyamine、Glycopyrronium、Dicyclomine、Loperamide 等

兒童使用時，抗膽鹼與心臟效應特別需要留意。完整警語與禁忌請參考原廠仿單（香港衛生署仿單資料尚未取得）。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- ADHD 是預測中證據最完整的方向：有正腎上腺素機轉的合理性，且有多篇文獻指出三環類（含 imipramine）可作為刺激劑無效時的二線選擇。但目前無臨床試驗，文獻多為回顧或小型研究，證據等級僅 L3。
- 安全性顧慮（心臟、抗膽鹼作用）明顯，且仿單資料尚缺，須設置防護條件。

**若要推進需要：**
- 取得香港衛生署仿單的警語與禁忌資料
- 補充 DrugBank 的作用機轉資料
- 系統性整理 imipramine 對 ADHD 的 RCT 與統合分析，並與 atomoxetine、desipramine 比較
- 建立兒童族群的心電圖與心血管監測計畫
- 其他預測項目（如強迫症）證據較弱、目前多屬研究性問題；ADHD 注意力不足型僅為上位疾病的衍生；其餘（如 faciodigitogenital syndrome、chondromyxoid fibroma）無合理機轉，其分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病間學到的相似性，而非生物學證據，皆建議暫不推進

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: imipramine hydrochloride prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bcd3b62a-88d4-49eb-b0aa-71e28cf40919) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

