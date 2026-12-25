---
layout: default
title: Flucloxacillin
parent: 僅模型預測 (L5)
nav_order: 381
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Flucloxacillin：預測新適應症為結膜炎 (Conjunctivitis)（證據等級 L5）。原適應症：香港許可證未登載適應症文字"
monitor_inn: "Flucloxacillin"
predicted_indications: ["conjunctivitis", "rheumatoid arthritis", "leprosy", "Prinzmetal angina", "conjunctivitis (disease)", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "thrombotic disease", "antithrombin deficiency type 2", "factor 5 excess with spontaneous thrombosis"]
---

# Flucloxacillin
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

## Flucloxacillin：從抗葡萄球菌感染到結膜炎
{: .text-alpha }

## 一句話總結

Flucloxacillin 是抗葡萄球菌的 β-內醯胺類（青黴素類）抗生素；香港含本藥成分的許可證皆為單方製劑（張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表）。
TxGNN 模型預測它可能對**結膜炎 (Conjunctivitis)** 有效，但目前**沒有臨床試驗**，僅有 **1 篇個案報告**，且該報告並未直接測試 flucloxacillin，因此證據非常薄弱。

<!-- review:begin hk-lic-20261201s-flucloxacillin-1 -->

> **查核更正（2026-12-01）**：原文為「Flucloxacillin 是抗葡萄球菌的 β-內醯胺類（青黴素類）抗生素，目前在香港有 3 張有效的單方許可證。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-flucloxacillin-1 -->

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證未登載適應症文字 |
| 預測新適應症 | 結膜炎 (Conjunctivitis) |
| TxGNN 預測分數 | 0.9984 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。根據已知資訊，flucloxacillin 屬於抗葡萄球菌的 β-內醯胺類抗生素，對金黃色葡萄球菌等革蘭氏陽性菌具活性。結膜炎的細菌性病原包括葡萄球菌，因此在生物學上有一定的合理性。

不過，目前找到的唯一文獻是淋球菌性淚腺炎的個案報告。該報告的病原體不同（淋病奈瑟菌），感染部位也不同（淚腺），並未評估 flucloxacillin 對結膜炎的效果。TxGNN 的高分屬於純計算預測，不能視為臨床證據。

其他排名較前的預測也值得留意：類風濕性關節炎、痲瘋病、變異型心絞痛、血栓性疾病等，要不是缺乏合理的機轉連結，就是文獻僅涉及感染處置或藥物不良反應，並非療效證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [41884366](https://pubmed.ncbi.nlm.nih.gov/41884366/) | 2026 | Case report | Case reports in ophthalmology | 淋球菌性淚腺炎個案；淋病奈瑟菌可引起超急性細菌性結膜炎，累及淚腺極為罕見。未涉及 flucloxacillin 的療效 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-42222 | FLUCLOXACILLIN CAP 250MG (BRIGHT FUTURE) | 單一成分 | BRIGHT FUTURE PHARMACEUTICALS FACTORY O/B BRIGHT FUTURE PHARMACEUTICAL… | 有效 |
| HK-50542 | FLUCLOXACILLIN ORAL SOLUTION 125MG/5ML | 單一成分 | THE INTERNATIONAL MEDICAL COMPANY LIMITED | 有效 |
| HK-51790 | FLUCLOXACILLIN CAP 250MG (ATHLONE) | 單一成分 | THE INTERNATIONAL MEDICAL COMPANY LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-flucloxacillin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Flucloxacillin 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | flucloxacillin (as sodium) | 3 |
| 註冊證持有商 | THE INTERNATIONAL MEDICAL COMPANY LIMITED | 2 |
| 註冊證持有商 | BRIGHT FUTURE PHARMACEUTICALS FACTORY O/B BRIGHT FUTURE PHARMACEUTICAL LABORATORIES LIMITED | 1 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-flucloxacillin-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

為預測新適應症所檢索的文獻中，另有 flucloxacillin 相關不良反應的個案報告，供風險評估參考：
- 長期使用 flucloxacillin 後發生顆粒球缺乏症（agranulocytosis）的個案，再次給藥後復發。
- 史蒂芬強生症候群／毒性表皮壞死溶解症（SJS/TEN）的致命個案，與 doxycycline 或 flucloxacillin 有關。

這些均為個案報告，無法推論發生率，但提示用藥時需留意血液學與嚴重皮膚反應。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 結膜炎預測僅有計算模型分數和一篇不直接相關的個案報告，沒有任何臨床試驗，實際證據不足以支持推進。
- 香港許可證缺少適應症文字，安全性與作用機轉資料也不完整，目前無法進行安全性篩選。

**若要推進需要：**
- 從香港衛生署網站取得仿單，補齊核准適應症、警語與禁忌症。
- 補充 flucloxacillin 的作用機轉資料（如 DrugBank）。
- 檢索 flucloxacillin 或同類抗葡萄球菌青黴素用於細菌性結膜炎的直接研究。
- 評估給藥途徑的可行性：現有劑型為口服膠囊和口服溶液，而結膜炎通常以局部（眼用）給藥，目前香港沒有眼用劑型。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「目前有 3 張有效單方」→「皆為單方」＋指向表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

