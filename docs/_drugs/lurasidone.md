---
layout: default
title: Lurasidone
parent: 僅模型預測 (L5)
nav_order: 545
drugbank_id: DB08815
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Lurasidone"
predicted_indications: ["retinal dystrophy with or without extraocular anomalies", "hydranencephaly (disease)", "congenital disorder of glycosylation with defective fucosylation", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "myopia X-linked", "syndromic myopia", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "myopia 26, X-linked, female-limited", "atypical glycine encephalopathy"]
description: "Lurasidone：預測新適應症為Retinal dystrophy with or without extraocular anomalies（證據等級 L5）。香港藥劑製品註冊：3 張（有效 3 張）"
---

# Lurasidone
{: .fs-9 }

證據等級: **L5** | 預測適應症: **9** 個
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

## Lurasidone: Retinal dystrophy with or without extraocular anomalies
{: .text-alpha }

## 一句話總結

Lurasidone 是一種非典型抗精神病藥，原本用於雙極性疾患與思覺失調症的治療。
但目前僅有 **1 個臨床試驗**（已撤回、未收案）與 **約 20 篇相關文獻**（多為指引、回顧與綜合分析），直接證據相當有限。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Retinal dystrophy with or without extraocular anomalies |
| TxGNN 預測分數 | 0.9995 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Lurasidone 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Lurasidone治療思覺失調症及雙極性憂鬱症的作用機轉尚不明確。然而，其對思覺失調症及雙極性憂鬱症的療效可能是經由中樞dopamine D 2及serotonin第2型（5HT 2A）受體拮抗作用的組合所介導。」英文原文："The mechanism of action of lurasidone in the treatment of schizophrenia and bipolar depression is unclear. However, its efficacy in schizophrenia and bipolar depression could be mediated through a combination of central dopamine D 2 and serotonin Type 2 (5HT 2A ) receptor antagonism."（[DailyMed: Latuda (lurasidone hydrochloride) prescribing information, Sumitomo Pharma America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=afad3051-9df2-4c54-9684-e8262a133af8)，版本日期 2025-01-31；查閱日期 2026-11-19）。就已知資訊，Lurasidone 屬於非典型抗精神病藥，一般認為其藥理與 D2／5-HT2A 拮抗，以及 5-HT7／5-HT1A 活性有關，這些作用可能與情緒發作的調節相關。

需要注意，這並不是典型的「藥物再利用」案例。Lurasidone 本來就已被核准用於雙極性疾患（主要是雙極性憂鬱），預測的「躁狂型」與已核准的憂鬱發作屬於不同的疾病階段。兩者同屬雙極性疾患，因此模型預測有其合理性，但現有證據並未直接證實它對躁狂發作有效。

此外，文獻中有一篇個案報告描述 Lurasidone 誘發躁狂（PMID 31298818），提醒在躁狂適應症上需要審慎看待。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT01932541](https://clinicaltrials.gov/study/NCT01932541) | Phase 4 | 已撤回 | 0 | 開放標籤、8 週，評估 Lurasidone 用於 6–17 歲兒童與青少年躁狂（雙極 I、II 型及光譜疾患）；未收任何受試者，無療效或安全性數據 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [39557452](https://pubmed.ncbi.nlm.nih.gov/39557452/) | 2024 | 系統性回顧／劑量反應統合分析 | BMJ Mental Health | 探討 Lurasidone 用於雙極性憂鬱的最佳劑量、療效、接受度與代謝／內分泌影響 |
| [37595997](https://pubmed.ncbi.nlm.nih.gov/37595997/) | 2023 | 系統性回顧／網絡統合分析 | Lancet Psychiatry | 比較急性雙極性憂鬱各藥物療效與耐受性 |
| [38487836](https://pubmed.ncbi.nlm.nih.gov/38487836/) | 2024 | 系統性回顧／網絡統合分析 | Eur Psychiatry | 比較 FDA 核准非典型抗精神病藥（含 Lurasidone）用於雙極性憂鬱 |
| [33177610](https://pubmed.ncbi.nlm.nih.gov/33177610/) | 2021 | 系統性回顧／網絡統合分析 | Mol Psychiatry | 比較雙極性疾患維持期的抗精神病藥與情緒穩定劑 |
| [38618207](https://pubmed.ncbi.nlm.nih.gov/38618207/) | 2024 | 網絡統合分析 | EClinicalMedicine | 評估抗精神病藥與情緒穩定劑對雙極性疾患代謝的影響 |
| [29536616](https://pubmed.ncbi.nlm.nih.gov/29536616/) | 2018 | 治療指引 | Bipolar Disorders | CANMAT/ISBD 2018 雙極性疾患治療指引 |
| [34599629](https://pubmed.ncbi.nlm.nih.gov/34599629/) | 2021 | 治療建議 | Bipolar Disorders | CANMAT/ISBD 混合型表現的處置建議 |
| [37815563](https://pubmed.ncbi.nlm.nih.gov/37815563/) | 2023 | Review | JAMA | 雙極性疾患診斷與治療回顧 |
| [36472471](https://pubmed.ncbi.nlm.nih.gov/36472471/) | 2022 | Review | J Child Adolesc Psychopharmacol | 兒童雙極性疾患躁狂／混合發作與憂鬱發作的藥物治療流程 |
| [31298818](https://pubmed.ncbi.nlm.nih.gov/31298818/) | 2019 | 個案報告 | Prim Care Companion CNS Disord | Lurasidone 誘發躁狂 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-64806 | LATUDA TABLETS 40MG | 單一成分 | DKSH HONG KONG LIMITED | 有效 |
| HK-64804 | LATUDA TABLETS 80MG | 單一成分 | DKSH HONG KONG LIMITED | 有效 |
| HK-67186 | LATUDA TABLETS 20MG | 單一成分 | DKSH HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證皆為單一成分製劑，持有人為 DKSH Hong Kong Limited。

<!-- review:begin hk-lic-20261201s-lurasidone-1 -->

> **查核更正（2026-12-01）**：原文為「三張許可證皆為單一成分、有效狀態，持有人為 DKSH Hong Kong Limited。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-lurasidone-1 -->

<!-- review:begin hk-lf-20261225-lurasidone-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Lurasidone 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | lurasidone hydrochloride | 3 |
| 註冊證持有商 | DKSH HONG KONG LIMITED | 3 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-lurasidone-1 -->

## 安全性考量

- **知識圖譜標示的禁忌或需謹慎疾病**（來自知識圖譜關聯，非仿單文字）：
  - 神經與心血管：直立性低血壓、姿位性心搏過速症候群、多重系統萎縮、癲癇、中風與腦血管疾病、短暫性腦缺血發作、椎基底動脈循環不全
  - 代謝：高血糖、糖尿病、糖尿病酮酸中毒、高脂血症
  - 血液：嗜中性白血球減少、顆粒球缺乏症、白血球減少
  - 肝腎：肝衰竭、肝病、膽囊疾病、腎功能不全
  - 運動與其他：抗精神病藥惡性症候群、遲發性運動障礙及相關運動異常、高泌乳素血症（含泌乳素瘤）
- **藥物交互作用**：資料庫共查得 100 筆，以下為部分範例。
  - 重大 (Major)：Bupropion、Aprepitant、Morphine、Clarithromycin
  - 中度 (Moderate)：Acarbose、Metformin、Pioglitazone、Alogliptin、Canagliflozin、Epinephrine、Dexamethasone、Cimetidine 等（多與血糖調控或抗膽鹼作用有關）

其餘仿單層級的警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 唯一的相關臨床試驗已撤回、未收案，沒有任何療效或安全性數據；現有文獻多為指引與回顧，且主要針對已核准的雙極性憂鬱，並非躁狂。證據僅達 L4。
- 這並非真正的新適應症再利用，且有 Lurasidone 誘發躁狂的個案報告，需先釐清風險。

**若要推進需要：**
- 取得作用機轉（MOA）資料並補足機轉分析
- 蒐集 Lurasidone 用於急性躁狂的 RCT 或系統性回顧證據，並釐清與已核准適應症的差異
- 取得香港仿單的警語、禁忌與核准適應症文字，完成安全性篩選
- 評估知識圖譜所列禁忌疾病（代謝、血液、心血管、錐體外症狀等）的監測計畫
- 重新評估兒童與青少年族群試驗的可行性

**其他預測適應症說明：** 排名第 2 至第 10 的預測（視網膜失養症、無腦迴畸形、糖基化先天異常、多小腦迴畸形、X 連鎖近視、症候群性近視、Charcot-Marie-Tooth 1G 型、非典型甘胺酸腦病變等）僅有模型分數，均無臨床試驗或文獻支持，也找不到合理的機轉關聯，建議列為 Hold。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Latuda (lurasidone hydrochloride) prescribing information, Sumitomo Pharma America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=afad3051-9df2-4c54-9684-e8262a133af8) |
| 2026-12-01 | 「三張皆單一成分、有效」→「上表所列皆為單一成分」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

