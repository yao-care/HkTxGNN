---
layout: default
title: Diazepam
parent: 高證據等級 (L1-L2)
nav_order: 272
evidence_level: L2
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "DIAZEPAM"
predicted_indications: ["insomnia (disease)", "cauda equina syndrome", "sleep disorder, initiating and maintaining sleep", "attention deficit hyperactivity disorder, inattentive type", "hallucinogen abuse", "barbiturate abuse", "antidepressant type abuse", "specific developmental disorder", "attention deficit-hyperactivity disorder", "obsolete neurogenic bladder (disease)"]
description: "Diazepam：預測新適應症為失眠 (insomnia (disease))（證據等級 L2）。香港藥劑製品註冊：25 張（有效 25 張）"
---

# Diazepam
{: .fs-9 }

證據等級: **L2** | 預測適應症: **10** 個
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

## Diazepam: 失眠 (insomnia (disease))
{: .text-alpha }

## 一句話總結

Diazepam（地西泮）是苯二氮平類藥物，透過增強 GABA-A 受體作用產生鎮靜與抗焦慮效果。
TxGNN 模型預測它可能對**失眠 (insomnia (disease))** 有效，
目前**沒有臨床試驗登記**，文獻有 **18 篇**，其中直接比較 diazepam 與其他安眠藥用於失眠的雙盲試驗僅 1 篇（1981 年）。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 失眠 (insomnia (disease)) |
| TxGNN 預測分數 | 1.0000 |
| 證據等級 | L2 |
| 香港上市 | 上市中（有效許可證 25 張／共 25 張） |
| 許可證數 | 25 張（有效 25 張） |
| 建議決策 | Proceed with Guardrails |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Diazepam 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Diazepam 用於所列適應症的作用機轉，被認為涉及增強抑制性神經傳導物質 γ-胺基丁酸（GABA）的作用，此作用源於其與 GABA A 受體苯二氮平類位點的結合。」英文原文："The mechanism of action of diazepam for the listed indications is thought to involve potentiation of gamma aminobutyric acid (GABA), an inhibitory neurotransmitter, resulting from binding at the benzodiazepine site of the GABA A receptor."（[DailyMed: Valium (diazepam) prescribing information, Waylis Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=260e2041-2bb3-482f-850e-b5d47a7bdbe6)，版本日期 2026-10-06；查閱日期 2026-11-19）。根據已知的藥理資訊，diazepam 是 GABA-A 受體的正向異位調節劑（PAM），可增強抑制性神經傳導，產生鎮靜與助眠效果。一篇 2024 年的綜述指出，苯二氮平類（如 diazepam）廣泛用於癲癇、焦慮與失眠等神經精神疾病。

從機轉看，失眠與神經興奮性過高、入睡潛伏期延長有關，GABA-A 增強作用理論上可縮短入睡時間、增加睡眠連續性。不過 diazepam 半衰期長，可能造成隔日鎮靜，並有依賴性及影響睡眠結構的風險，且臨床上已有短期睡眠障礙的非適應症使用，因此並非真正全新的藥物再利用訊號。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [6113175](https://pubmed.ncbi.nlm.nih.gov/6113175/) | 1981 | 雙盲對照試驗 | J Int Med Res | 100 名失眠門診病人、為期 7 天，lormetazepam 1 mg 在縮短入睡時間等方面優於 diazepam 5 mg |
| [15252823](https://pubmed.ncbi.nlm.nih.gov/15252823/) | 2004 | 系統性回顧/統合分析 | Hum Psychopharmacol | 比較 Z 類藥物與包含 diazepam 在內的苯二氮平類用於短期失眠 |
| [39581171](https://pubmed.ncbi.nlm.nih.gov/39581171/) | 2024 | Review | Bioorg Chem | 回顧 GABA-A 調節劑（含 diazepam）於癲癇、焦慮、失眠等的臨床應用與鎮靜等副作用 |
| [36692463](https://pubmed.ncbi.nlm.nih.gov/36692463/) | 2023 | 統合分析 | Acta Pharm | 評估鎮靜藥物在老年慢性病患者的劑量與不良反應 |
| [40583063](https://pubmed.ncbi.nlm.nih.gov/40583063/) | 2025 | Cohort | Cell Mol Biol Lett | 長期使用苯二氮平類及 Z 類藥物與乳癌風險惡化相關 |
| [23330992](https://pubmed.ncbi.nlm.nih.gov/23330992/) | 2013 | Review | Expert Opin Drug Metab Toxicol | 抗焦慮藥物的藥物動力學 |
| [32623439](https://pubmed.ncbi.nlm.nih.gov/32623439/) | 2020 | 動物實驗 | Med Sci Monit | 失眠大鼠模型中以 diazepam 作為對照，評估黃連素的效果 |
| [31770357](https://pubmed.ncbi.nlm.nih.gov/31770357/) | 2019 | Review | Med Lett Drugs Ther | 大麻與大麻素藥物綜述 |

<!-- review:begin hk-lt-20261225-diazepam-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Diazepam 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT03246620](https://clinicaltrials.gov/study/NCT03246620) | Oral Olanzapine Versus Haloperidol or Diazepam | Phase 4 | Terminated | 12 | Queen Elizabeth Hospital | 2017-09-01 – 2018-06-01 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-diazepam-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-11468 | DIAZEPAM TAB 2MG | 單一成分 | UNICORN LABORATORIES O/B AMERICAN UNICORN LABORATORIES LIMITED | 有效 |
| HK-45358 | DIAZEPAM INJ 5MG/ML | 單一成分 | LUEN CHEONG HONG LTD | 有效 |
| HK-67325 | DIAZEPAM TEVA RECTAL SOLUTION 5MG/2.5ML | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-34828 | DIAZEPAM-LIPURO INJ 0.5% | 單一成分 | B. BRAUN MEDICAL (HK) LTD | 有效 |
| HK-61111 | DIAZEPAM-HAMELN INJECTION 5MG/ML | 單一成分 | MEKIM LTD | 有效 |

上表列出其中 5 張（共 25 張）。

<!-- licenses:end -->

香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。

<!-- review:begin hk-lic-20261117-diazepam-1 -->

> **查核更正（2026-11-24）**：原文為「本地資料目前列出的許可證至少 20 張，皆為有效的單一成分許可證，此清單可能不完整。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證皆為單一成分，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-diazepam-1 -->

<!-- review:begin hk-lf-20261225-diazepam-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Diazepam 在資料中有 25 項註冊，其中 25 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | diazepam | 25 |
| 註冊證持有商 | SYNCO (H.K.) LIMITED | 4 |
| 註冊證持有商 | UNICORN LABORATORIES O/B AMERICAN UNICORN LABORATORIES LIMITED | 3 |
| 註冊證持有商 | STAR MEDICAL SUPPLIES LTD | 3 |
| 註冊證持有商 | LUEN CHEONG HONG LTD | 3 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 3 |
| 註冊證持有商 | 其餘 6 項 | 9 |
| 製劑類別 | 單一成分 | 25 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 25 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-diazepam-1 -->

## 安全性考量

- **藥物交互作用**：已查得 100 筆交互作用紀錄，其中重要者包括：
  - 與 Morphine 為**嚴重 (Major)** 等級（中樞神經與呼吸抑制風險）。
  - 與 Bupropion、Aprepitant、Omeprazole、Esomeprazole、Cimetidine、Clarithromycin、Cisapride、Clotrimazole、Dronabinol、Metoclopramide、Miconazole 為**中度 (Moderate)** 等級。
  - 與 Dexamethasone、Betamethasone 及多種制酸劑（氫氧化鋁、碳酸鈣、氫氧化鎂等）為輕度 (Minor) 等級。
- **文獻提示的風險**：長半衰期導致隔日鎮靜、依賴與戒斷、影響睡眠結構，以及老年族群的跌倒與認知風險。

警語與禁忌症的仿單文字目前未能取得，請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 目前僅有 1 篇 1981 年的雙盲對照試驗直接涉及 diazepam 與失眠，沒有安慰劑對照的 Phase 3 試驗，故證據等級定為 L2。該試驗中 diazepam 還不如對照藥 lormetazepam，加上長效、依賴性與隔日鎮靜等限制，其角色有限，宜視為研究假說而非積極推進的新適應症。

**若要推進需要：**
- 以現代標準設計的安慰劑對照或與現行首選藥物比較的隨機試驗，評估 diazepam 對失眠的療效與安全性。
- 取得完整的仿單警語、禁忌症與作用機轉資料。
- 針對老年人及有呼吸、肝功能或物質濫用風險的族群，制訂用藥限制與監測計畫（含短期、低劑量、限制療程）。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「本地資料目前列出的許可證至少 20 張，皆為有效的單一成分許可證，此清單可能不完」→「香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Valium (diazepam) prescribing information, Waylis Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=260e2041-2bb3-482f-850e-b5d47a7bdbe6) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 25 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

