---
layout: default
title: Fluoxetine
parent: 僅模型預測 (L5)
nav_order: 391
evidence_level: L5
indication_count: 8
monitor_inn: "FLUOXETINE"
predicted_indications: ["paranoid personality disorder", "schizoid personality disorder", "histrionic personality disorder (disease)", "schizotypal personality disorder", "benign paroxysmal torticollis of infancy", "manic bipolar affective disorder", "phobic disorder", "Ohdo syndrome and variants"]
last_modified_at: 2026-11-24
description: "Fluoxetine：預測新適應症為妄想型人格障礙 (paranoid personality disorder)（證據等級 L5）。香港藥劑製品註冊：22 張（有效 22 張）"
---

# Fluoxetine
{: .fs-9 }

證據等級: **L5** | 預測適應症: **8** 個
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

## Fluoxetine: 妄想型人格障礙 (paranoid personality disorder)
{: .text-alpha }

## 一句話總結

Fluoxetine 是一種選擇性血清素再吸收抑制劑（SSRI），知識圖譜記錄它與憂鬱症、焦慮症、強迫症、暴食症等疾病有關聯。
TxGNN 模型預測它可能對**妄想型人格障礙 (Paranoid Personality Disorder)** 有效，但目前**沒有任何臨床試驗**，文獻也只有一般性的回顧和世代研究，沒有直接證明 fluoxetine 對此疾病有效。這個預測目前只是模型推論。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 妄想型人格障礙 (paranoid personality disorder) |
| TxGNN 預測分數 | 0.9992 |
| 證據等級 | L5（僅有模型預測） |
| 香港上市 | 上市中（有效許可證 22 張／共 22 張） |
| 許可證數 | 22 張（有效 22 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Fluoxetine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「雖然 PROZAC 的確切機轉尚不明，但推測與其抑制 CNS 神經元對血清素的回收有關。」英文原文："Although the exact mechanism of PROZAC is unknown, it is presumed to be linked to its inhibition of CNS neuronal uptake of serotonin."（[DailyMed: Prozac (fluoxetine hydrochloride) prescribing information, Dista Products Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c88f33ed-6dfb-4c5e-bc01-d8e36dd97299)，版本日期 2026-01-08；查閱日期 2026-11-19）。Fluoxetine 屬於 SSRI 類藥物，透過調節血清素系統作用。理論上，它可能改善與人格障礙並存的焦慮、憂鬱或衝動等症狀。

不過，這種關聯並非妄想型人格障礙特有。目前取得的文獻是人格障礙與憂鬱症共病的一般性回顧，以及 A 群人格障礙（含妄想型、孤僻型、思覺失調型）的藥物治療回顧，並未顯示 fluoxetine 對妄想型人格障礙本身有效。0.9992 的高分只是模型預測，不能視為臨床證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [29955451](https://pubmed.ncbi.nlm.nih.gov/29955451/) | 2016 | 回顧 | The Mental Health Clinician | 回顧 A 群人格障礙（含妄想型）的藥物治療，未顯示 fluoxetine 有特定療效 |
| [36853245](https://pubmed.ncbi.nlm.nih.gov/36853245/) | 2023 | 回顧 | JAMA | 邊緣型人格障礙的整體回顧，非針對妄想型人格障礙 |
| [12214786](https://pubmed.ncbi.nlm.nih.gov/12214786/) | 2002 | 回顧 | Psychological Medicine | 憂鬱門診病人以 fluoxetine 治療前後，觀察人格障礙診斷的穩定性及與憂鬱改善的關係 |
| [12524634](https://pubmed.ncbi.nlm.nih.gov/12524634/) | 2003 | 世代研究 | Comprehensive Psychiatry | 183 位憂鬱症病人（隨機分派至 fluoxetine 或 nortriptyline），比較邊緣型人格障礙病人與其他病人的特徵和結果 |
| [17637578](https://pubmed.ncbi.nlm.nih.gov/17637578/) | 2000 | 世代研究 | CNS Spectrums | 以 clozapine 治療的妄想型思覺失調症病人，探討社交焦慮和病前人格障礙 |
| [21371699](https://pubmed.ncbi.nlm.nih.gov/21371699/) | 2011 | 世代研究 | Comprehensive Psychiatry | 比較童年、青少年、成年發病憂鬱症的臨床特徵 |
| [26703328](https://pubmed.ncbi.nlm.nih.gov/26703328/) | 2016 | 回顧 | J Dev Behav Pediatr | 多囊性卵巢症候群與精神科診斷的病例討論，與本預測關聯薄弱 |

<!-- review:begin hk-lt-20261225-fluoxetine-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Fluoxetine 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01174394](https://clinicaltrials.gov/study/NCT01174394) | Electroacupuncture Combined With Antidepressants for Post-stroke Depression | N/A | Completed | 43 | Tung Wah Hospital - Rehabilitation Unit, Department of Medicine · Kowloon Hospital - Department of Psychiatry · Kowloon Hospital - Department of Rehabilitation | 2010-05 – 2013-02 |
| [NCT01479920](https://clinicaltrials.gov/study/NCT01479920) | A Positron Emission Topographic (PET) Study on Depression Patient With Electroacupuncture | N/A | Completed | 36 | Department of Diagnostic Radiology, The University of Hong Kong | 2012-06 – 2015-05 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-fluoxetine-1 -->

## 香港上市資訊

香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，以下僅列出部分許可證。許可證資料未載明核准適應症文字。

<!-- review:begin hk-lic-20261117-fluoxetine-1 -->

> **查核更正（2026-11-24）**：原文為「香港共有至少 20 張含 fluoxetine 的單方許可證，皆為有效狀態，以下僅列出 5 張，完整清單可能更多。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證皆為單一成分，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-fluoxetine-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68820 | APO-FLUOXETINE CAPSULES 20MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-35706 | MAGRILAN CAP 20MG | 單一成分 | STAR MEDICAL SUPPLIES LTD | 有效 |
| HK-68648 | AROZAC CAPSULES 10MG | 單一成分 | APT PHARMA LIMITED | 有效 |
| HK-30503 | PROZAC CAP 20MG | 單一成分 | ELI LILLY ASIA, INC. | 有效 |
| HK-60977 | FLUOXETINE CAPSULES BP 20MG | 單一成分 | AUROBINDO PHARMA LIMITED | 有效 |

上表列出其中 5 張（共 22 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-fluoxetine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Fluoxetine 在資料中有 22 項註冊，其中 22 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | fluoxetine (as hydrochloride) | 22 |
| 註冊證持有商 | HIND WING CO LTD | 4 |
| 註冊證持有商 | TRENTON-BOMA LTD | 3 |
| 註冊證持有商 | STAR MEDICAL SUPPLIES LTD | 2 |
| 註冊證持有商 | APT PHARMA LIMITED | 2 |
| 註冊證持有商 | CHRISTO PHARM LTD | 2 |
| 註冊證持有商 | 其餘 9 項 | 9 |
| 製劑類別 | 單一成分 | 22 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 22 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-fluoxetine-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯疾病**（非仿單內容，僅供參考）：癲癇、雙極性疾患、肝病／肝衰竭／肝硬化、糖尿病／糖尿病酮酸中毒、嗜中性白血球低下、顆粒球缺乏症、凝血疾病、攝護腺肥大、高血脂、中風／腦血管疾患、心肌梗塞等。
- **藥物交互作用**：共查得 100 筆，其中列為嚴重 (Major) 的包括 Bupropion、Lorcaserin、Diethylpropion、Dolasetron、Eliglustat、Palonosetron、Cisapride。中度 (Moderate) 的包括 Acetylsalicylic acid（阿斯匹靈）、Clarithromycin、Morphine、Famotidine 等。

仿單警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗，文獻也沒有直接證明 fluoxetine 對妄想型人格障礙有效，證據僅為模型預測（L5）。
- 此疾病與 fluoxetine 原有的憂鬱、焦慮用途的關聯只是推論，目前不建議推進。

**若要推進需要：**
- 取得 fluoxetine 的作用機轉資料，並釐清它與妄想型人格障礙病理的關聯。
- 取得香港仿單的警語與禁忌資料。
- 設計針對妄想型人格障礙的小規模前導研究，或系統性搜尋 fluoxetine 用於 A 群人格障礙的文獻。
- 評估共病憂鬱或焦慮族群中的獲益與風險，並規劃安全性監測。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「香港共有至少 20 張含 fluoxetine 的單方許可證，皆為有效狀態，以下」→「香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Prozac (fluoxetine hydrochloride) prescribing information, Dista Products Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c88f33ed-6dfb-4c5e-bc01-d8e36dd97299) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 22 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

