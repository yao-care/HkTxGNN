---
layout: default
title: Acetylcysteine
parent: 高證據等級 (L1-L2)
nav_order: 20
evidence_level: L2
indication_count: 10
monitor_inn: "ACETYLCYSTEINE"
predicted_indications: ["thrombotic disease", "closed-angle glaucoma", "nasal cavity disease", "dry eye syndrome", "pharyngitis", "acute laryngopharyngitis", "tracheal disease", "transient ischemic attack (disease)", "laryngotracheitis", "angle-closure glaucoma"]
last_modified_at: 2026-11-24
description: "Acetylcysteine：預測新適應症為血栓性疾病 (thrombotic disease)（證據等級 L2）。香港藥劑製品註冊：38 張（有效 36 張）"
---

# Acetylcysteine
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

## Acetylcysteine：黏液溶解劑／抗氧化硫醇 → 血栓性疾病 (thrombotic disease)
{: .text-alpha }

## 一句話總結

Acetylcysteine 是一種含硫醇基的黏液溶解劑，具抗氧化活性。
TxGNN 模型預測它可能對**血栓性疾病 (thrombotic disease)** 有效，
目前有 **7 個臨床試驗**和 **20 篇文獻**列於此預測之下，但其中直接針對血栓性微血管病變（TA-TMA、TTP）的證據最為相關，多數結果尚未公開。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 血栓性疾病 (thrombotic disease) |
| TxGNN 預測分數 | 0.9996 |
| 證據等級 | L2 |
| 香港上市 | 上市中（有效許可證 36 張／共 38 張） |
| 許可證數 | 38 張（有效 36 張） |
| 建議決策 | Proceed with Guardrails |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Acetylcysteine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Acetylcysteine 已證實可減輕 acetaminophen 過量後肝損傷的程度。Acetaminophen 劑量達 150 mg/kg 或以上與肝毒性有關。Acetylcysteine 保護肝臟的方式，可能是維持或恢復穀胱甘肽濃度，或作為替代受質與 acetaminophen 的反應性代謝物結合，從而使該代謝物解毒。」英文原文："Acetylcysteine has been shown to reduce the extent of liver injury following acetaminophen overdose. Acetaminophen doses of 150 mg/kg or greater have been associated with hepatotoxicity. Acetylcysteine probably protects the liver by maintaining or restoring the glutathione levels, or by acting as an alternate substrate for conjugation with, and thus detoxification of, the reactive metabolite of acetaminophen."（[DailyMed: Acetadote (acetylcysteine) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=472f158a-5ab9-4308-8e49-1116e6ea3d39)，版本日期 2025-04-30；查閱日期 2026-11-19）。不過依據已整理的研究資料，Acetylcysteine 是一種硫醇化合物，可還原超大型 von Willebrand 因子 (VWF) 多聚體中的雙硫鍵，降低 VWF 與血小板的結合，進而減少微血栓形成。這一點獲得小鼠與狒狒 TTP 模型的前臨床研究支持。

此外，它具有抗氧化作用，可能減輕移植相關血栓性微血管病變 (TA-TMA) 中的內皮細胞損傷。

需要注意：訊號最強的是 TMA／TTP 類型的疾病，並非所有血栓性疾病。對於一般靜脈或動脈血栓，目前沒有直接證據。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT03252925](https://clinicaltrials.gov/study/NCT03252925) | Phase 3 | 已完成 | 170 | NAC 用於移植相關血栓性微血管病變 (TA-TMA)，安全性與療效評估；提供的資料未載明結果 |
| [NCT07279610](https://clinicaltrials.gov/study/NCT07279610) | Phase 2/3 | 進行中（不再招募） | 44 | 單臂試驗，NAC 治療 TA-TMA；尚無結果 |
| [NCT03636932](https://clinicaltrials.gov/study/NCT03636932) | Phase 2 | 已完成 | 40 | RENACTIF：隨機雙盲交叉試驗，NAC 用於降低腎功能不全患者的血栓表型 |
| [NCT01808521](https://clinicaltrials.gov/study/NCT01808521) | Early Phase 1 | 已完成 | 3 | 疑似 TTP 的先導研究，樣本過小，無法支持療效 |
| [NCT04368598](https://clinicaltrials.gov/study/NCT04368598) | Phase 2 | 未知 | 44 | 高劑量 dexamethasone 併用 NAC 治療新診斷免疫性血小板低下症 (ITP)，與血栓僅間接相關 |
| [NCT05551624](https://clinicaltrials.gov/study/NCT05551624) | Early Phase 1 | 已完成 | 15 | Atorvastatin 併用 NAC 於 ITP 的血小板數探索，間接相關 |
| [NCT03460808](https://clinicaltrials.gov/study/NCT03460808) | Phase 1/2 | 未知 | 200 | Atorvastatin、NAC 與 danazol 併用於類固醇抗藥或復發 ITP，併用設計干擾 NAC 效果判讀 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [41977015](https://pubmed.ncbi.nlm.nih.gov/41977015/) | 2026 | 系統性回顧 | Journal of Clinical Medicine | NAC 治療 TTP 的系統性回顧與批判性評讀 |
| [42338865](https://pubmed.ncbi.nlm.nih.gov/42338865/) | 2026 | 系統性回顧 | Cureus | NAC 作為 TTP 輔助治療的系統性回顧 |
| [37311880](https://pubmed.ncbi.nlm.nih.gov/37311880/) | 2023 | 回溯性世代研究 | Annals of Hematology | 探討 NAC 與後天性 TTP 病患院內死亡率的關聯 |
| [28011677](https://pubmed.ncbi.nlm.nih.gov/28011677/) | 2017 | 前臨床（小鼠／狒狒） | Blood | NAC 在 TTP 動物模型中的作用 |
| [32243196](https://pubmed.ncbi.nlm.nih.gov/32243196/) | 2020 | 回顧 | Expert Review of Hematology | 整理 TTP 的再利用藥物與新藥，包括 NAC |
| [28416507](https://pubmed.ncbi.nlm.nih.gov/28416507/) | 2017 | Review | Blood | TTP 的病理機轉與治療概述 |
| [33540569](https://pubmed.ncbi.nlm.nih.gov/33540569/) | 2021 | Review | Journal of Clinical Medicine | TTP 的病理生理、診斷與處置 |
| [36410267](https://pubmed.ncbi.nlm.nih.gov/36410267/) | 2022 | Review | Journal of Infection and Public Health | NAC 於 COVID-19（含促血栓狀態）的證據現況 |

<!-- review:begin hk-lt-20261225-acetylcysteine-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Acetylcysteine 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT03900988](https://clinicaltrials.gov/study/NCT03900988) | Intravenous N-acetylcysteine and Oseltamivir Versus Oseltamivir in Adults Hospitalized With Influenza and Pneumonia | Phase 3 | Recruiting | 160 | Prince of Wales Hospital | 2023-05-08 – 2027-12-31 |
| [NCT05706402](https://clinicaltrials.gov/study/NCT05706402) | N-acetylcysteine (NAC) for the Treatment of Acute Exacerbation of COPD | Phase 3 | Unknown | 80 | Queen Mary Hospital | 2023-09-18 – 2025-09-30 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-acetylcysteine-1 -->

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。以下列出 5 張主要許可證，其核准適應症文字在本次資料中均未記載。

<!-- review:begin hk-lic-20261117-acetylcysteine-1 -->

> **查核更正（2026-11-24）**：原文為「香港共有至少 20 張有效許可證（資料可能不完整），均為單一成分製劑。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-acetylcysteine-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-63073 | ADVANCE MUCOLYTIC POWDER 200MG/SACHET | 單一成分 | SYNMOSA BIOPHARMA (HONG KONG) COMPANY LIMITED | 有效 |
| HK-52560 | ACTEIN GRANULES 100MG | 單一成分 | SYNMOSA BIOPHARMA (HONG KONG) COMPANY LIMITED | 有效 |
| HK-65198 | AZEIN CAPSULES 200MG | 單一成分 | HEALTHCARE PHARMASCIENCE LIMITED | 有效 |
| HK-54293 | MICOSTEINE POWDER FOR ORAL SUSP 200MG/SACHET | 單一成分 | EUROPHARM LAB CO LTD | 有效 |
| HK-42254 | FLUIMUCIL INJ 300MG/3ML | 單一成分 | ZENFIELDS (H.K.) LIMITED | 有效 |

上表列出其中 5 張（共 38 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-acetylcysteine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Acetylcysteine 在資料中有 38 項註冊，其中 36 項仍在現行名單，2 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | acetylcysteine | 32 |
| 有效成分組合（註冊名單原文） | acetylcysteine; acetyltyrosine; alanine; arginine; asparagine; aspartic acid; glutamic acid; glycine; histidine; isoleucine; leucine; lysine acetate; methionine; ornithine hydrochloride; phenylalanine; proline; serine; threonine; tryptophan; valine | 1 |
| 有效成分組合（註冊名單原文） | acetylcysteine; tuaminoheptane sulfate | 1 |
| 有效成分組合（註冊名單原文） | acetylcysteine; alanine; arginine; aspartic acid; calcium chloride dihydrate; dipotassium hydrogen phosphate; disodium hydrogen phosphate dodecahydrate; glucose; glutamic acid; glycine; histidine; isoleucine; leucine; lysine hydrochloride; magnesium sulfate heptahydrate; methionine; phenylalanine; potassium chloride; proline; serine; sodium citrate dihydrate; sodium lactate; thiamine (as hydrochloride); threonine; tryptophan; tyrosine; valine; zinc sulfate heptahydrate | 1 |
| 有效成分組合（註冊名單原文） | acetylcysteine; acetyltyrosine; alanine; arginine; glycine; histidine; isoleucine; leucine; lysine acetate; malic acid; methionine; phenylalanine; proline; serine; taurine; threonine; tryptophan; valine | 1 |
| 註冊證持有商 | SYNMOSA BIOPHARMA (HONG KONG) COMPANY LIMITED | 7 |
| 註冊證持有商 | EUROPHARM LAB CO LTD | 6 |
| 註冊證持有商 | ZENFIELDS (H.K.) LIMITED | 6 |
| 註冊證持有商 | LAFARGE CO., LIMITED | 3 |
| 註冊證持有商 | KAREN LABORATORIES O/B KAREN PHARMACEUTICAL CO LTD | 3 |
| 註冊證持有商 | 其餘 10 項 | 11 |
| 製劑類別 | 單一成分 | 32 |
| 製劑類別 | 複方 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 36 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-acetylcysteine-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共記錄 100 筆交互作用，等級多為「未知」。較具代表性者包括：Insulin human（吸入型，中度）、Activated charcoal（輕微）；另有 pantoprazole、omeprazole、metformin、morphine、doxycycline 等列為未知等級。

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 已有 1 個完成的 Phase 3 試驗（NCT03252925）與 1 個進行中的 Phase 2/3 試驗直接針對 TA-TMA，另有 TTP 的系統性回顧與動物模型支持，機轉合理。但已提供的資料未載明試驗結果，療效尚未確認，因此證據等級維持 L2。
- 證據集中在 TMA／TTP，不能外推到一般血栓性疾病。

**若要推進需要：**
- 取得 NCT03252925 與 NCT07279610 的實際結果，確認 TA-TMA 的療效與安全性
- 明確界定目標族群（TA-TMA 或 TTP），而非泛指血栓性疾病
- 補齊原廠仿單的警語、禁忌症與適應症資料，並確認靜脈注射劑型的用法與劑量
- 補充詳細作用機轉資料

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「香港共有至少 20 張有效許可證（資料可能不完整），均為單一成分製劑。」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Acetadote (acetylcysteine) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=472f158a-5ab9-4308-8e49-1116e6ea3d39) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 36 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

