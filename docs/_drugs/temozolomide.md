---
layout: default
title: Temozolomide
parent: 僅模型預測 (L5)
nav_order: 855
evidence_level: L5
indication_count: 1
monitor_inn: "TEMOZOLOMIDE"
predicted_indications: ["cauda equina neoplasm"]
last_modified_at: 2026-11-24
description: "Temozolomide：預測新適應症為馬尾腫瘤（證據等級 L5）。原適應症：知識圖譜記錄：退行性星狀細胞瘤、星狀細胞瘤（不含神經膠質母細胞瘤）、腦部神經膠質母細胞瘤"
---

# Temozolomide
{: .fs-9 }

證據等級: **L5** | 預測適應症: **1** 個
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

## Temozolomide：從腦部神經膠質瘤到馬尾腫瘤
{: .text-alpha }

## 一句話總結

Temozolomide 是口服烷化劑，知識圖譜中記錄的原適應症為退行性星狀細胞瘤、星狀細胞瘤（不含神經膠質母細胞瘤）及腦部神經膠質母細胞瘤。
TxGNN 模型預測它可能對**馬尾腫瘤 (Cauda Equina Neoplasm)** 有效，
目前**沒有臨床試驗**，僅有 **3 篇文獻**（皆為病例報告，其中僅 1 篇與此疾病相關）。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜記錄：退行性星狀細胞瘤、星狀細胞瘤（不含神經膠質母細胞瘤）、腦部神經膠質母細胞瘤（香港許可證未載明適應症文字） |
| 預測新適應症 | 馬尾腫瘤 |
| TxGNN 預測分數 | 0.9930 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 17 張／共 17 張） |
| 許可證數 | 17 張（有效 17 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

Temozolomide 是口服烷化劑，會使 DNA 甲基化（O6-鳥嘌呤、N7-鳥嘌呤、N3-腺嘌呤），造成細胞毒性損傷並誘導細胞凋亡。其敏感性主要取決於 MGMT 啟動子的甲基化狀態。根據美國 FDA 核准的 Temozolomide 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Temozolomide 本身並無直接活性，但在生理 pH 下會快速經非酵素性轉化為反應性化合物 5-(3-methyltriazen-1-yl)-imidazole-4-carboxamide（MTIC）。MTIC 的細胞毒性被認為主要源於 DNA 烷化作用，主要發生在鳥嘌呤的 O 6 及 N 7 位置，此作用會造成 DNA 雙股斷裂，並導致細胞程序性死亡。」英文原文："Temozolomide is not directly active but undergoes rapid nonenzymatic conversion at physiologic pH to the reactive compound 5-(3-methyltriazen-1-yl)-imidazole-4-carboxamide (MTIC). The cytotoxicity of MTIC is thought to be primarily due to DNA alkylation, mainly at the O 6 and N 7 positions of guanine, which causes DNA double strand breaks and results in programmed cell death."（[DailyMed: Temodar (temozolomide) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046a9011-3911-4d3f-a15f-fbb56d5aad56)，版本日期 2026-02-20；查閱日期 2026-11-19）。

馬尾區域最常見的腫瘤是黏液乳突型室管膜瘤，以及其他神經膠質或神經外胚層來源的腫瘤。這些都是與星狀細胞瘤、神經膠質母細胞瘤相近的中樞神經系統腫瘤，因此透過 DNA 烷化的細胞毒性作用，機轉上有合理的關聯。

不過，本報告沒有此腫瘤類型的 MGMT 或其他生物標記資料。0.993 的 TxGNN 分數是計算模型的預測，不能取代臨床證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [29270703](https://pubmed.ncbi.nlm.nih.gov/29270703/) | 2018 | 病例報告 | European Spine Journal | Temozolomide 對一例多次復發、併腦脊髓液播散的脊髓黏液乳突型室管膜瘤顯示明顯療效 |
| [42760727](https://pubmed.ncbi.nlm.nih.gov/42760727/) | 2026 | 病例報告 | Medicine | 鼻腔 NUT 癌合併放射治療的多模式治療反應；與馬尾腫瘤無直接關聯 |
| [18706663](https://pubmed.ncbi.nlm.nih.gov/18706663/) | 2009 | 病例報告 | Neuro-Chirurgie | 腦橋神經膠質瘤患兒併發隱球菌性神經腦膜炎；與馬尾腫瘤無直接關聯 |

上述文獻皆為單一病例報告，證據力有限。其中 PMID 29270703 討論的是脊髓黏液乳突型室管膜瘤（此類腫瘤好發於終絲／馬尾區），與本預測最為接近，但並非直接針對「馬尾腫瘤」這一疾病的研究，故不足以將證據等級提升。

<!-- review:begin hk-lt-20261225-temozolomide-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Temozolomide 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00943826](https://clinicaltrials.gov/study/NCT00943826) | A Study of Bevacizumab (Avastin®) in Combination With Temozolomide and Radiotherapy in Participants With Newly Diagnosed Glioblastoma | Phase 3 | Completed | 921 | Dr Stephen Yau; Clinical oncology · Hong Kong Sanatorium & Hospital; Comprehensive Oncology Centre · Queen Mary Hospital; Microbiology Dept. | 2009-06-29 – 2015-09-09 |
| [NCT02573324](https://clinicaltrials.gov/study/NCT02573324) | A Study of ABT-414 in Participants With Newly Diagnosed Glioblastoma (GBM) With Epidermal Growth Factor Receptor (EGFR) Amplification | Phase 3 | Completed | 691 | Prince of Wales Hospital /ID# 143952 | 2015-01-04 – 2022-04-04 |
| [NCT03899155](https://clinicaltrials.gov/study/NCT03899155) | Pan Tumor Rollover Study | Phase 2 | Recruiting | 1500 | Queen Mary Hospital | 2019-08-09 – 2029-08-25 |
| [NCT07492680](https://clinicaltrials.gov/study/NCT07492680) | A Study of Navlimetostat (BMS-986504) Monotherapy and in Combination With Other Agents in Participants With Advanced and/or Metastatic Solid Tumors Wi… | Phase 2 | Recruiting | 254 | Queen Mary Hospital · Local Institution - 0063 | 2026-07-27 – 2032-05-20 |
| [NCT04560166](https://clinicaltrials.gov/study/NCT04560166) | Naxitamab and GM-CSF in Combination With IT in Patients With High-Risk Neuroblastoma | Phase 2 | Terminated | 2 | Hong Kong Children's Hospital | 2021-11-08 – 2022-09-21 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 5 項，表中列出 5 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-temozolomide-1 -->

## 香港上市資訊

下表列出部分主要許可證（香港含本藥成分的許可證皆為單一成分製劑）。資料中未提供核准適應症文字與劑型。

<!-- review:begin hk-lic-20261201s-temozolomide-1 -->

> **查核更正（2026-12-01）**：原文為「下表列出 5 張主要許可證（共 17 張，皆為有效的單一成分製劑）。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-temozolomide-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-53861 | TEMODAL CAP 5MG | 單一成分 | MERCK SHARP & DOHME (ASIA) LTD | 有效 |
| HK-53858 | TEMODAL CAP 20MG | 單一成分 | MERCK SHARP & DOHME (ASIA) LTD | 有效 |
| HK-53859 | TEMODAL CAP 100MG | 單一成分 | MERCK SHARP & DOHME (ASIA) LTD | 有效 |
| HK-53860 | TEMODAL CAP 250MG | 單一成分 | MERCK SHARP & DOHME (ASIA) LTD | 有效 |
| HK-62467 | TEMOZOLOMIDE CAPSULES 100MG | 單一成分 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |

上表列出其中 5 張（共 17 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-temozolomide-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Temozolomide 在資料中有 17 項註冊，其中 17 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | temozolomide | 17 |
| 註冊證持有商 | LOTUS PHARMACEUTICAL HK LIMITED | 5 |
| 註冊證持有商 | JACOBSON MARKETING LIMITED | 4 |
| 註冊證持有商 | MERCK SHARP & DOHME (ASIA) LTD | 4 |
| 註冊證持有商 | JULIUS CHEN & COMPANY (HK) LIMITED | 2 |
| 註冊證持有商 | HONG KONG MEDICAL SUPPLIES LTD | 2 |
| 製劑類別 | 單一成分 | 17 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 17 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-temozolomide-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（烷化劑） |
| 骨髓抑制風險 | 中至高（知識圖譜記錄的禁忌關聯包含嗜中性白血球減少、血小板減少、全血球減少、再生不良性貧血） |
| 致吐性分級 | 中度（依藥物類別判斷） |
| 監測項目 | CBC（含分類與血小板）、肝功能 |
| 處置防護 | 需依細胞毒性藥物處置規範操作 |

詳細警語請參考原廠仿單。

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（非仿單文字）：肝衰竭、血小板減少、嗜中性白血球減少、顆粒球缺乏症、貧血、巨球性貧血、肺囊蟲病、全血球減少、淋巴球減少、骨髓增生異常症候群、特發性再生不良性貧血、再生不良性貧血。
- **藥物交互作用**：共查得 100 筆，以下為主要項目。
  - 中度：Naltrexone
  - 輕度：Levofloxacin
  - 等級未明：Pantoprazole、Omeprazole、Lansoprazole、Metformin、Morphine、Prednisone、Hydrocortisone 等

仿單的警語與禁忌資料尚未取得，完整安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何直接研究馬尾腫瘤的臨床試驗，文獻僅有 1 篇相近腫瘤（脊髓黏液乳突型室管膜瘤）的單一病例報告，證據等級為 L5，目前屬於研究假說階段。
- 仿單的安全性資料尚未取得，無法進入安全性篩選。

**若要推進需要：**
- 取得香港衛生署仿單，確認核准適應症、警語與禁忌
- 補充 DrugBank 的作用機轉資料
- 針對馬尾區腫瘤（如黏液乳突型室管膜瘤）進行系統性文獻回顧，並蒐集 MGMT 甲基化狀態等生物標記資料
- 評估是否具備設計前瞻性研究或登錄式觀察研究的可行性

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Temodar (temozolomide) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046a9011-3911-4d3f-a15f-fbb56d5aad56) |
| 2026-12-01 | 「列 5 張（共 17 張，皆有效單一成分）」→「列部分；皆為單一成分」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 17 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 5 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

