---
layout: default
title: Hydroquinone
parent: 僅模型預測 (L5)
nav_order: 446
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Hydroquinone：預測新適應症為脂漏性角化症 (Seborrheic Keratosis)（證據等級 L5）。原適應症：香港許可證未載明適應症文字"
monitor_inn: "HYDROQUINONE"
predicted_indications: ["seborrheic keratosis", "vulvar inverted follicular keratosis", "exanthem (disease)", "lichen disease"]
---

# Hydroquinone
{: .fs-9 }

證據等級: **L5** | 預測適應症: **4** 個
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

## Hydroquinone：從色素沉著相關外用治療到脂漏性角化症
{: .text-alpha }

## 一句話總結

Hydroquinone（對苯二酚）是外用美白／淡斑成分，透過抑制酪胺酸酶來減少黑色素生成。
TxGNN 模型預測它可能對**脂漏性角化症 (Seborrheic Keratosis)** 有效，
但目前**沒有臨床試驗**，僅有 **1 篇間接的觀察性文獻**，證據相當有限。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證未載明適應症文字 |
| 預測新適應症 | 脂漏性角化症 (Seborrheic Keratosis) |
| TxGNN 預測分數 | 0.9973 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Hydroquinone 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「局部塗抹hydroquinone可抑制酪胺酸經酵素氧化為3,4-二羥基苯丙胺酸（dopa）的過程（Denton, C. et al., 1952）1，並抑制黑色素細胞的其他代謝過程（Jimbow, K. et al., 1974）2，從而使皮膚產生可逆性色素脫失。暴露於陽光或紫外線下會使已漂白的區域重新產生色素沉著（Parrish, L.A. et al., 1978）3。」英文原文："Topical application of hydroquinone produces a reversible depigmentation of the skin by inhibition of the enzymatic oxidation of tyrosine to 3,4-dihydroxyphenylalanine (dopa) (Denton, C. et al., 1952)1 and suppression of other melanocyte metabolic processes (Jimbow, K. et al., 1974)2. Exposure to sunlight or ultraviolet light will cause repigmentation of bleached areas (Parrish, L.A. et al., 1978)3."（[DailyMed: Hydroquinone 4% (hydroquinone) prescribing information, Acella Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=595dfc50-ee6f-41b5-ab5b-4c293aee342b)，版本日期 2026-07-10；查閱日期 2026-11-19）。根據已知資訊，Hydroquinone 能抑制酪胺酸酶、降低黑色素合成，是常見的外用淡斑成分。

脂漏性角化症常帶有色素沉著，因此理論上，減少黑色素可能使病灶顏色變淡。不過，脂漏性角化症本質上是表皮細胞的良性增生，淡化色素並不會改變病灶本身的增生特性。

目前唯一的文獻是針對亞洲患者顏面色素異常的複合治療觀察性研究，屬於間接證據，無法證明 Hydroquinone 對此病灶有效。高預測分數僅代表計算模型的推論。

### 其他預測適應症（供參考）

| 排名 | 預測適應症 | TxGNN 分數 | 證據等級 | 說明 |
|------|-----------|-----------|---------|------|
| 2 | 外陰部倒置性毛囊角化症 (Vulvar Inverted Follicular Keratosis) | 0.9964 | L5 | 無試驗與文獻，僅有模型預測；此為罕見良性病灶，淡化色素缺乏明確治療依據 |
| 3 | 皮疹 (Exanthem) | 0.9942 | L5 | 僅有間接證據，相關性限於皮疹後的色素沉著 |
| 4 | 苔蘚樣疾病 (Lichen Disease) | 0.9907 | L4 | 僅有綜述與個案報告，最多只能處理色素問題，無法處理發炎本身 |

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [33046430](https://pubmed.ncbi.nlm.nih.gov/33046430/) | 2021 | 前瞻性觀察性研究 | J Plast Reconstr Aesthet Surg | 針對亞洲患者顏面多種色素異常提出複合治療流程，屬間接證據，並未單獨驗證 Hydroquinone 對脂漏性角化症的療效 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-64187 | TRI-LUSTRA CREAM | 複方 | LSB (HK) LIMITED | 有效 |
| HK-54161 | TRI-LUMA CREAM | 複方 | GALDERMA HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

上表許可證皆為複方（fluocinolone acetonide、hydroquinone、tretinoin），狀態見表中「狀態」欄。

<!-- review:begin hk-lic-20261124b-hydroquinone-1 -->

> **查核更正（2026-11-24）**：原文為「兩張許可證皆為單一成分、有效狀態。」。已更正：依衞生署藥物辦公室註冊名單的成分欄，含本藥成分的許可證皆為複方；原句的單一成分／複方說法或張數跟註冊名單不符（舊報告依證據包以「;;」切成分，每張都算成單方）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124b-hydroquinone-1 -->

<!-- review:begin hk-lf-20261225-hydroquinone-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Hydroquinone 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | fluocinolone acetonide; hydroquinone; tretinoin | 2 |
| 註冊證持有商 | LSB (HK) LIMITED | 1 |
| 註冊證持有商 | GALDERMA HONG KONG LIMITED | 1 |
| 製劑類別 | 複方 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-hydroquinone-1 -->

## 安全性考量

- **知識圖譜中的禁忌疾病關聯**（來自 TxGNN 知識圖譜的藥物－疾病禁忌關係，並非仿單內容）：曬傷、腎上腺皮質功能不全、艾迪生氏病、皮膚萎縮、微血管擴張、微血管疾病、遺傳性出血性微血管擴張症、周邊血管疾病、間歇性跛行、周邊動脈疾病、異位性濕疹、皮膚炎。

其餘安全性資訊（警語、禁忌症、藥物交互作用）請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前沒有任何臨床試驗，唯一的文獻是間接的觀察性研究，證據等級僅為 L4。
- 脂漏性角化症是良性增生性病灶，Hydroquinone 的淡化色素機轉無法直接解釋治療效益。高預測分數僅是模型推論。

**若要推進需要：**
- 取得香港原廠仿單，確認核准適應症、警語與禁忌症
- 補充詳細的作用機轉資料
- 設計針對脂漏性角化症的對照研究，或系統性回顧 Hydroquinone 用於色素性良性病灶的資料
- 評估外用劑型與目標病灶的給藥途徑相容性
- 若與知識圖譜中的禁忌疾病（如皮膚萎縮、皮膚炎）重疊，需先釐清安全性風險

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Hydroquinone 4% (hydroquinone) prescribing information, Acella Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=595dfc50-ee6f-41b5-ab5b-4c293aee342b) |
| 2026-11-24 | 「兩張許可證皆為單一成分、有效狀態。」→「上表許可證皆為複方（fluocinolone acetoni」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

