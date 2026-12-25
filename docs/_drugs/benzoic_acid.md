---
layout: default
title: Benzoic Acid
parent: 僅模型預測 (L5)
nav_order: 107
evidence_level: L5
indication_count: 10
monitor_inn: "BENZOIC ACID"
predicted_indications: ["bronchitis", "severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "dry eye syndrome", "palmar fibromatosis", "Ledderhose disease", "infantile digital fibromatosis", "hereditary angioedema with C1Inh deficiency", "posterior leukoencephalopathy syndrome", "C1 inhibitor deficiency"]
last_modified_at: 2026-11-24
description: "Benzoic Acid：預測新適應症為支氣管炎 (bronchitis)（證據等級 L5）。香港藥劑製品註冊：34 張（有效 34 張）"
---

# Benzoic Acid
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

## Benzoic Acid：抗菌防腐／角質溶解劑 → 支氣管炎 (bronchitis)
{: .text-alpha }

## 一句話總結

Benzoic Acid（苯甲酸）是一種具防腐、抗菌與外用角質溶解及抗黴菌作用的成分。
TxGNN 模型預測它可能對**支氣管炎 (bronchitis)** 有效，但目前**沒有臨床試驗**，僅有 2 篇間接相關文獻，且皆未直接研究苯甲酸，因此屬於純模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 支氣管炎 (bronchitis) |
| TxGNN 預測分數 | 0.9998 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 34 張／共 34 張） |
| 許可證數 | 34 張（有效 34 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。苯甲酸一般作為防腐劑與外用抗菌、抗黴菌、角質溶解成分使用，主要見於外用製劑與浸泡粉劑。

就現有資料而言，找不到苯甲酸與支氣管炎之間可信的機轉關聯。取得的兩篇文獻，一篇討論瑞格列奈（repaglinide）用於第 2 型糖尿病，另一篇討論可溶性環氧化物水解酶抑制劑在吸菸誘發 COPD 的動物模型，兩者都沒有研究苯甲酸。

因此，0.9998 的高分僅代表模型計算結果，不能視為療效證據。香港現有製劑皆為外用或粉劑型態，與呼吸道疾病的給藥途徑也不相符。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [11577798](https://pubmed.ncbi.nlm.nih.gov/11577798/) | 2001 | Review | Drugs | 瑞格列奈在第 2 型糖尿病的治療回顧；與苯甲酸及支氣管炎無直接關係 |
| [22180869](https://pubmed.ncbi.nlm.nih.gov/22180869/) | 2012 | 動物研究 | Am J Respir Cell Mol Biol | 可溶性環氧化物水解酶抑制劑用於吸菸誘發 COPD 模型；未涉及苯甲酸 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-03692 | RADISOL ACID SALICYLIC APPLICATION | 複方 | MARCHING PHARMACEUTICAL LIMITED | 有效 |
| HK-04644 | FUNGIFAX CREAM | 複方 | MEDIPHARMA LTD | 有效 |
| HK-06925 | RING WORM OINT | 複方 | YEE TIN TONG LTD | 有效 |
| HK-09902 | WHITFIELD'S OINT | 複方 | MEDIPHARMA LTD | 有效 |
| HK-13684 | MYCOTAN SOLN (EXTERNAL) | 複方 | ADVANCE PHARMACEUTICAL COMPANY LIMITED | 有效 |

上表列出其中 5 張（共 34 張）。

<!-- licenses:end -->

本地許可證資料中的核准適應症文字與劑型均未記載，香港含本藥成分的許可證皆為複方，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。已登記的產品包括 JEAUBAO POWDER（HK-57660）、WHITFIELD'S OINT（HK-09902）、NAFUGIN CREAM（HK-17373）、NEBODERM SPRAY（HK-45960）、COMPOUND BENZOIC ACID OINT（HK-45764）等，各許可證的狀態見上表。

<!-- review:begin hk-lic-20261117-benzoic_acid-1 -->

> **查核更正（2026-11-24）**：原文為「本地許可證資料中的核准適應症文字與劑型均未記載，且清單可能不完整。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證皆為複方，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-benzoic_acid-1 -->

<!-- review:begin hk-lic-20261201s-benzoic_acid-1 -->

> **查核更正（2026-12-01）**：原文為「已登記的產品包括 JEAUBAO POWDER（HK-57660）、WHITFIELD'S OINT（HK-09902）、NAFUGIN CREAM（HK-17373）、NEBODERM SPRAY（HK-45960）、COMPOUND BENZOIC ACID OINT（HK-45764）等，目前均為有效狀態。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-benzoic_acid-1 -->

<!-- review:begin hk-lf-20261225-benzoic_acid-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Benzoic Acid 在資料中有 34 項註冊，其中 34 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | benzoic acid; boric acid; salicylic acid | 13 |
| 有效成分組合（註冊名單原文） | benzoic acid; salicylic acid | 8 |
| 有效成分組合（註冊名單原文） | benzoic acid; betamethasone (as dipropionate); salicylic acid | 3 |
| 有效成分組合（註冊名單原文） | benzoic acid; camphor; menthol; phenol; salicylic acid | 3 |
| 有效成分組合（註冊名單原文） | benzoic acid; menthol; phenol; salicylic acid | 2 |
| 有效成分組合（註冊名單原文） | benzoic acid; borneol; menthol; phenol; salicylic acid | 2 |
| 有效成分組合（註冊名單原文） | 其餘 3 項 | 3 |
| 註冊證持有商 | UNICORN LABORATORIES O/B AMERICAN UNICORN LABORATORIES LIMITED | 12 |
| 註冊證持有商 | MARCHING PHARMACEUTICAL LIMITED | 6 |
| 註冊證持有商 | MEDIPHARMA LTD | 4 |
| 註冊證持有商 | MEYER PHARMACEUTICALS LTD | 3 |
| 註冊證持有商 | ADVANCE PHARMACEUTICAL COMPANY LIMITED | 3 |
| 註冊證持有商 | 其餘 6 項 | 6 |
| 製劑類別 | 複方 | 34 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 34 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-benzoic_acid-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何直接研究苯甲酸與支氣管炎的臨床試驗或文獻，證據等級為 L5，僅為模型預測。
- 現有外用製劑的給藥途徑與呼吸道疾病不符，且找不到合理的機轉關聯。

**若要推進需要：**
- 取得苯甲酸的作用機轉資料，並評估其與支氣管炎病理的關聯。
- 進行體外或動物模型的前臨床研究。
- 評估適合呼吸道的給藥途徑與劑型。
- 取得原廠仿單的警語、禁忌與交互作用資訊，進行安全性篩檢。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「本地許可證資料中的核准適應症文字與劑型均未記載，且清單可能不完整。」→「本地許可證資料中的核准適應症文字與劑型均未記載，香港含本藥成」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-12-01 | 「均為有效」→「狀態見上表」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 34 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

