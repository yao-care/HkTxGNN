---
layout: default
title: Ibritumomab Tiuxetan
parent: 僅模型預測 (L5)
nav_order: 451
evidence_level: L5
indication_count: 8
monitor_inn: "IBRITUMOMAB TIUXETAN"
predicted_indications: ["acute lymphoblastic/lymphocytic leukemia", "small intestinal Burkitt lymphoma", "small intestinal mucosa-associated lymphoid tissue lymphoma", "thyroid gland mucosa-associated lymphoid tissue lymphoma", "breast mucosa-associated lymphoid tissue lymphoma", "tonsillar lymphoma", "mantle cell lymphoma", "chronic lymphocytic leukemia/small lymphocytic lymphoma with immunoglobulin heavy chain variable-region gene somatic hypermutation"]
last_modified_at: 2026-11-24
description: "Ibritumomab Tiuxetan：預測新適應症為Acute lymphoblastic/lymphocytic leukemia（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Ibritumomab Tiuxetan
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

## Ibritumomab Tiuxetan: Acute lymphoblastic/lymphocytic leukemia
{: .text-alpha }

## 一句話總結

Ibritumomab Tiuxetan 是以釔-90 (Y-90) 標記的抗 CD20 放射免疫治療抗體，知識圖譜中記錄的使用範圍為濾泡性淋巴瘤與成熟 B 細胞腫瘤。
TxGNN 模型預測它可能對**被套細胞淋巴瘤 (Mantle Cell Lymphoma)** 有效，
目前有 **20 個臨床試驗**和 **20 篇文獻**與此方向相關，其中包含直接研究被套細胞淋巴瘤的 Phase 2 試驗。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Acute lymphoblastic/lymphocytic leukemia |
| TxGNN 預測分數 | 0.9978 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Proceed with Guardrails |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ibritumomab Tiuxetan 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Ibritumomab tiuxetan可專一性地與CD20抗原（人類B淋巴球限制性分化抗原，Bp35）結合。Ibritumomab tiuxetan對CD20抗原的表觀親和力（K D）約介於14至18 nM之間。」英文原文："Ibritumomab tiuxetan binds specifically to the CD20 antigen (human B-lymphocyte-restricted differentiation antigen, Bp35). The apparent affinity (K D ) of ibritumomab tiuxetan for the CD20 antigen ranges between approximately 14 to 18 nM."（[DailyMed: Zevalin (ibritumomab tiuxetan) prescribing information, Acrotech Biopharma Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=25d367dc-da65-44c9-a844-1bf15339c285)，版本日期 2023-04-25；查閱日期 2026-11-19）。根據已知資訊，Ibritumomab Tiuxetan 是以 Y-90 標記的抗 CD20 抗體，藉由抗體鎖定 CD20 陽性的 B 細胞，並由 Y-90 釋放 β 輻射殺傷腫瘤細胞。

被套細胞淋巴瘤細胞表現 CD20，且對放射線敏感。Y-90 的 β 射線具有「交叉火力」效應，也能影響鄰近未被抗體結合的腫瘤細胞。因此機轉上適用於被套細胞淋巴瘤是合理的。

臨床資料顯示，已有單藥用於復發／難治型疾病、一線治療後鞏固，以及搭配 BEAM/BEAC 移植前處理、bortezomib 等組合的 Phase 2 研究。不過這些試驗規模偏小，且多為單臂設計，資料中未見 Phase 3 隨機對照試驗。

## 臨床試驗證據

以下列出與被套細胞淋巴瘤最相關的 10 個試驗：

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00038623](https://clinicaltrials.gov/study/NCT00038623) | Phase 2 | 完成 | 35 | Y-90 ibritumomab 用於復發／難治型被套細胞淋巴瘤，為單臂試驗，直接相關 |
| [NCT00514475](https://clinicaltrials.gov/study/NCT00514475) | Phase 2 | 完成 | 160 | 一線治療後未達完全緩解者，於移植前處理 BEAM/BEAC 加入 Y-90 ibritumomab |
| [NCT00070447](https://clinicaltrials.gov/study/NCT00070447) | Phase 2 | 完成 | 未提供 | R-CHOP 後接 Y-90 ibritumomab，用於未曾治療的被套細胞淋巴瘤 |
| [NCT00505232](https://clinicaltrials.gov/study/NCT00505232) | Phase 2 | 完成 | 30 | 抗 CD20 + Hyper-CVAD 誘導，之後以 Y-90 ibritumomab 鞏固 |
| [NCT00119730](https://clinicaltrials.gov/study/NCT00119730) | Phase 2 | 完成 | 30 | 簡短 FMR 化療後接 Zevalin，用於復發型被套細胞淋巴瘤 |
| [NCT01497275](https://clinicaltrials.gov/study/NCT01497275) | Phase 2 | 提前終止 | 5 | Zevalin 合併 bortezomib，因人數過少無法判讀療效 |
| [NCT00334438](https://clinicaltrials.gov/study/NCT00334438) | Phase 1 | 完成 | 12 | Zevalin 合併 bortezomib，僅提供組合安全性訊號 |
| [NCT00058292](https://clinicaltrials.gov/study/NCT00058292) | Phase 1 | 完成 | 44 | Y-90 ibritumomab 合併高劑量 BEAM 及幹細胞移植，可行性與安全性，族群為混合型淋巴瘤 |
| [NCT00438880](https://clinicaltrials.gov/study/NCT00438880) | Phase 1/2 | 完成 | 38 | CpG 7909、rituximab 合併 Y-90 Zevalin，為混合型 B 細胞非何杰金氏淋巴瘤 |
| [NCT01448928](https://clinicaltrials.gov/study/NCT01448928) | 不適用 | 完成 | 400 | 日本上市後藥物使用調查，涵蓋被套細胞淋巴瘤，提供真實世界安全性資訊 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [19770379](https://pubmed.ncbi.nlm.nih.gov/19770379/) | 2009 | Phase 2 試驗 | J Clin Oncol | Y-90 ibritumomab 用於復發／難治型被套細胞淋巴瘤的安全性與療效 |
| [24652994](https://pubmed.ncbi.nlm.nih.gov/24652994/) | 2014 | Phase 2 試驗 | Blood | Nordic MCL3：未達完全緩解者於 BEAM/C 加入 Y-90 ibritumomab 後接受移植 |
| [22851557](https://pubmed.ncbi.nlm.nih.gov/22851557/) | 2012 | Phase 2 試驗 | J Clin Oncol | E1499：R-CHOP 後以 Y-90 ibritumomab 鞏固，用於未曾治療的被套細胞淋巴瘤 |
| [27780968](https://pubmed.ncbi.nlm.nih.gov/27780968/) | 2017 | Phase 2 長期追蹤 | Leukemia | E1499 研究的 10 年追蹤 |
| [30961415](https://pubmed.ncbi.nlm.nih.gov/30961415/) | 2019 | Phase 2 試驗 | Leuk Lymphoma | 不適合高劑量治療的患者以 Y-90 鞏固，8 年追蹤 |
| [26702476](https://pubmed.ncbi.nlm.nih.gov/26702476/) | 2016 | Phase 2 試驗 | Clin Lymphoma Myeloma Leuk | 第一線自體幹細胞移植後以 Y-90 ibritumomab 鞏固 |
| [23753021](https://pubmed.ncbi.nlm.nih.gov/23753021/) | 2013 | Phase 2 試驗 | Haematologica | R-hyperCVAD 交替 R-MTX-Ara-C 後以 Y-90 ibritumomab 鞏固（GELTAMO） |
| [21812533](https://pubmed.ncbi.nlm.nih.gov/21812533/) | 2012 | Phase 1 試驗 | Leuk Lymphoma | Ibritumomab 合併 bortezomib，用於復發／難治型被套細胞及低惡性度 B 細胞淋巴瘤 |
| [17722077](https://pubmed.ncbi.nlm.nih.gov/17722077/) | 2008 | Review | Am J Hematol | 被套細胞淋巴瘤的抗 CD20 免疫治療回顧 |
| [28978845](https://pubmed.ncbi.nlm.nih.gov/28978845/) | 2017 | Review | Rinsho Ketsueki | 被套細胞淋巴瘤治療回顧 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-54925 | ZEVALIN FOR INFUSION 1.6MG/ML | 單一成分 | GLOBAL MEDICAL SOLUTIONS HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-ibritumomab_tiuxetan-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Ibritumomab Tiuxetan 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | ibritumomab tiuxetan | 1 |
| 註冊證持有商 | GLOBAL MEDICAL SOLUTIONS HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-ibritumomab_tiuxetan-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 放射免疫治療（Y-90 標記抗 CD20 抗體） |
| 骨髓抑制風險 | 請參考原廠仿單；輻射劑量會影響骨髓，併用移植前處理或化療時須特別留意 |
| 致吐性分級 | 請參考原廠仿單 |
| 監測項目 | 血球計數（CBC，含分類與血小板）、肝腎功能 |
| 處置防護 | 屬放射性藥品，須依放射性藥物處置規範操作 |

## 安全性考量

- **藥物交互作用**：已完成交互作用查詢，共 100 筆。其中列為 Major 的包括 acetylsalicylic acid（阿斯匹靈）、ibuprofen、ketorolac、abciximab、acalabrutinib、adalimumab、alteplase、anagrelide、antithrombin III 等，多與出血風險（抗血小板、NSAID、抗凝血或溶栓藥物）或免疫抑制相關。Moderate 的包括 alemtuzumab、anakinra、zidovudine、sibutramine 及部分疫苗等。

主要警語與禁忌症資料不足，請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 有多項直接以被套細胞淋巴瘤為對象的 Phase 2 試驗與發表文獻（含復發／難治型單藥及一線鞏固），但多為小型單臂研究，且沒有 Phase 3 隨機對照試驗，證據以 L2 為上限。
- 資料中未提供香港許可證的核准適應症文字（註冊情況見本頁快速總覽與許可證表），無法確認被套細胞淋巴瘤是否在核准範圍內。

<!-- review:begin hk-lic-20261201s-ibritumomab_tiuxetan-1 -->

> **查核更正（2026-12-01）**：原文為「香港已有 1 張有效許可證，但資料中未提供核准適應症文字，無法確認被套細胞淋巴瘤是否在核准範圍內。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-ibritumomab_tiuxetan-1 -->

**若要推進需要：**
- 取得香港衛生署仿單，確認核准適應症、警語與禁忌症
- 取得作用機轉的詳細資料
- 與現行標準治療（含 BTK 抑制劑等新型標靶藥物）比較療效與定位
- 擬定骨髓抑制監測計畫，以及放射性藥品的處置與防護流程
- 評估是否需要隨機對照試驗或真實世界資料來確認效益

---

**附註：其他預測適應症**

另有 7 個預測適應症（急性淋巴芽細胞白血病、小腸 Burkitt 淋巴瘤、小腸／甲狀腺／乳房 MALT 淋巴瘤、扁桃腺淋巴瘤、突變型慢性淋巴球性白血病／小淋巴球淋巴瘤）目前僅有模型預測，無臨床試驗或文獻，證據等級均為 L5，建議決策為 Hold。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Zevalin (ibritumomab tiuxetan) prescribing information, Acrotech Biopharma Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=25d367dc-da65-44c9-a844-1bf15339c285) |
| 2026-12-01 | 「已有 1 張有效許可證」→ 註冊情況指向快速總覽與許可證表；理由其餘保留 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

