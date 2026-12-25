---
layout: default
title: Prasterone
parent: 僅模型預測 (L5)
nav_order: 723
evidence_level: L5
indication_count: 10
monitor_inn: "PRASTERONE"
predicted_indications: ["heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2", "thrombophilia", "severe nonproliferative diabetic retinopathy", "thrombophilia due to protein S deficiency, autosomal recessive", "scleroderma (disease)", "complement component 4a deficiency", "pseudo-von Willebrand disease", "primary release disorder of platelets"]
last_modified_at: 2026-11-24
description: "Prasterone：預測新適應症為肝素輔因子 2 缺乏症 (Heparin Cofactor 2 Deficiency)（證據等級 L5）。原適應症：香港許可證未載明核准適應症文字"
---

# Prasterone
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

## Prasterone：從知識圖譜記錄的紅斑性狼瘡與心因性性交疼痛，到肝素輔因子 2 缺乏症
{: .text-alpha }

## 一句話總結

Prasterone（DHEA，脫氫表雄固酮）在知識圖譜中記錄的相關用途包括系統性紅斑性狼瘡、兒童系統性紅斑性狼瘡與心因性性交疼痛。
TxGNN 模型預測它可能對**肝素輔因子 2 缺乏症 (Heparin Cofactor 2 Deficiency)** 有效。
目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證未載明核准適應症文字；知識圖譜記錄的關聯為系統性紅斑性狼瘡、兒童系統性紅斑性狼瘡、心因性性交疼痛（僅為知識圖譜關聯，非核准適應症） |
| 預測新適應症 | 肝素輔因子 2 缺乏症 (Heparin Cofactor 2 Deficiency) |
| TxGNN 預測分數 | 0.9999 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Prasterone 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Prasterone是一種不具活性的內源性類固醇，會轉化為具活性的雄性素及／或雌激素。INTRAROSA用於患有外陰及陰道萎縮之停經後婦女的作用機轉尚未完全確立。」英文原文："Prasterone is an inactive endogenous steroid and is converted into active androgens and/or estrogens. The mechanism of action of INTRAROSA in postmenopausal women with vulvar and vaginal atrophy is not fully established."（[DailyMed: Intrarosa (prasterone) prescribing information, Millicent US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ada639d4-bac0-2ad0-e053-2a95a90afce7)，版本日期 2026-07-17；查閱日期 2026-11-19）。Prasterone 是 DHEA，屬雄性素與雌性素的前驅物。藥理資料顯示它與甘胺酸受體 (Glycine Receptor) 有關聯，但這與凝血機轉並無直接連結。

肝素輔因子 2 缺乏症是一種絲胺酸蛋白酶抑制劑 (serpin) 缺乏的凝血疾病。有報告指 DHEA 可能影響凝血與纖維蛋白溶解，但這屬推測，無法說明對此遺傳性缺乏症有治療作用。

這項預測來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，並非生物學證據，目前尚無機轉或臨床證據支持。

**其他預測適應症（皆為 L5，僅模型預測）：**

| 排名 | 疾病 | TxGNN 分數 | 建議 |
|------|------|-----------|------|
| 2 | 第五因子過多伴自發性血栓 | 0.9998 | Hold |
| 3 | 第 2 型抗凝血酶缺乏症 | 0.9998 | Hold |
| 4 | 血栓形成傾向 | 0.9991 | Hold |
| 5 | 重度非增殖性糖尿病視網膜病變 | 0.9925 | Hold |
| 6 | 蛋白 S 缺乏所致血栓形成傾向（體染色體隱性） | 0.9913 | Hold |
| 7 | 硬皮症 | 0.9911 | 列為研究問題 |
| 8 | 補體 C4A 缺乏症 | 0.9905 | Hold |
| 9 | 類血管性血友病 | 0.9901 | Hold |
| 10 | 血小板原發性釋放障礙 | 0.9901 | Hold |

其中硬皮症與知識圖譜中記錄的紅斑性狼瘡同屬自體免疫結締組織疾病，在生物學上相對連貫，可列為後續文獻與前臨床探索的研究問題。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66651 | INTRAROSA PESSARIES 6.5MG | 單一成分 | LEE'S PHARMACEUTICAL (H.K) LIMITED | 有效 |

<!-- licenses:end -->

此為單一成分製劑，狀態見上表。

<!-- review:begin hk-lic-20261201s-prasterone-1 -->

> **查核更正（2026-12-01）**：原文為「此為單一成分製劑，狀態為有效。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-prasterone-1 -->

<!-- review:begin hk-lf-20261225-prasterone-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Prasterone 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | prasterone | 1 |
| 註冊證持有商 | LEE'S PHARMACEUTICAL (H.K) LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-prasterone-1 -->

## 安全性考量

- **藥物交互作用／藥理交互**：藥理資料顯示，DHEA 作用於甘胺酸受體（所有亞型）。此為藥理標靶關聯，並無分級的臨床交互作用。
- **血栓風險提醒**：多項預測適應症屬凝血或血栓疾病。性類固醇對凝血的影響方向不明，可能增加血栓風險，推進前應先釐清安全性。

其餘安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗或文獻直接研究肝素輔因子 2 缺乏症，證據等級為 L5，僅有模型預測。
- 作用機轉資料缺乏，且 DHEA 對凝血的影響方向不明，存在潛在安全疑慮。

**若要推進需要：**
- 補充 DrugBank 的作用機轉資料。
- 取得香港衛生署仿單的警語與禁忌症。
- 進行系統性文獻檢索，確認 DHEA 與肝素輔因子 2 及凝血功能的關聯。
- 以前臨床研究驗證機轉，並先評估血栓安全性。
- 可優先針對硬皮症等自體免疫相關預測，另行評估探索價值。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Intrarosa (prasterone) prescribing information, Millicent US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ada639d4-bac0-2ad0-e053-2a95a90afce7) |
| 2026-12-01 | 「此為單一成分製劑，狀態為有效。…」→「此為單一成分製劑，狀態見上表。…」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

