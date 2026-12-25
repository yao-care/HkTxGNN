---
layout: default
title: Nevirapine
parent: 僅模型預測 (L5)
nav_order: 615
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-15
monitor_inn: "NEVIRAPINE"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Nevirapine：預測新適應症為貓後天免疫缺乏症候群 (feline acquired immunodeficiency syndrome)（證據等級 L5）。香港藥劑製品註冊：5 張（有效 4 張）"
---

# Nevirapine
{: .fs-9 }

證據等級: **L5** | 預測適應症: **3** 個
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

## Nevirapine: 貓後天免疫缺乏症候群 (feline acquired immunodeficiency syndrome)
{: .text-alpha }

## 一句話總結

Nevirapine 是一種非核苷類逆轉錄酶抑制劑（NNRTI），原本用於治療 HIV 感染與愛滋病。
TxGNN 模型預測它可能對**貓後天免疫缺乏症候群 (Feline Acquired Immunodeficiency Syndrome)** 有效，但目前**沒有臨床試驗**，僅有 **1 篇**體外生化與結構研究，且該研究顯示機轉支持度有限。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 貓後天免疫缺乏症候群 (feline acquired immunodeficiency syndrome) |
| TxGNN 預測分數 | 0.9985 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 4 張／共 5 張） |
| 許可證數 | 5 張（有效 4 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Nevirapine 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Nevirapine 是一種抗反轉錄病毒藥物。[…] Nevirapine 是 HIV-1 的非核苷類反轉錄酶抑制劑（NNRTI）。Nevirapine 直接與反轉錄酶（RT）結合，透過破壞該酶的催化位點，阻斷其 RNA 依賴性及 DNA 依賴性 DNA 聚合酶活性。」英文原文："Nevirapine is an antiretroviral drug. […] Nevirapine is a non-nucleoside reverse transcriptase inhibitor (NNRTI) of HIV-1. Nevirapine binds directly to reverse transcriptase (RT) and blocks the RNA-dependent and DNA-dependent DNA polymerase activities by causing a disruption of the enzyme's catalytic site."（[DailyMed: nevirapine prescribing information, Aurobindo Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f6c3eed-2a5d-46ed-9a7c-59715f338a15)，版本日期 2026-10-08；查閱日期 2026-11-19）。已知 Nevirapine 是 HIV-1 的非核苷類逆轉錄酶抑制劑，透過結合逆轉錄酶的 NNRTI 結合口袋來抑制病毒複製。貓免疫缺乏病毒 (FIV) 同屬慢病毒，也具有逆轉錄酶，這是模型給出高分的可能原因。

然而，2023 年的生化與結構比較研究（PMID 38031646）顯示，由於 NNRTI 結合口袋存在差異，NNRTI 類藥物對 FIV 逆轉錄酶的活性可能有限。換言之，高預測分數並未獲得機轉資料支持。

此外，這是獸醫適應症，與人類臨床應用無直接關聯。預測分數應視為計算模型的結果，不宜視為療效證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [38031646](https://pubmed.ncbi.nlm.nih.gov/38031646/) | 2023 | 體外生化／結構研究 | Journal of Veterinary Science | 比較 Nevirapine、Efavirenz、Rilpivirine 對貓與人類免疫缺乏病毒的作用；FIV 目前尚無有效治療，該研究探討 NNRTI 的潛力，結果顯示對 FIV 逆轉錄酶的活性有限 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-63478 | PMS-NEVIRAPINE TABLETS 200MG | 單一成分 | TRENTON-BOMA LTD | 有效 |
| HK-65069 | NEVIRAPINE TABLETS USP 200MG | 單一成分 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |
| HK-66786 | APT-NEVIRAPINE TABLETS 200MG | 單一成分 | JACOBSON MARKETING LIMITED | 有效 |
| HK-62889 | NEVIRAPINE TABLETS 200MG | 單一成分 | I & C (HONG KONG) LIMITED | 有效 |
| HK-64848 | NEVIRAPINE TABLETS USP 200MG | 單一成分 | CHEMILLENNIUM INTERNATIONAL (HK) LIMITED | 已註銷 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-nevirapine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Nevirapine 在資料中有 5 項註冊，其中 4 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | nevirapine | 4 |
| 註冊證持有商 | TRENTON-BOMA LTD | 1 |
| 註冊證持有商 | VIATRIS HEALTHCARE HONG KONG LIMITED | 1 |
| 註冊證持有商 | JACOBSON MARKETING LIMITED | 1 |
| 註冊證持有商 | I & C (HONG KONG) LIMITED | 1 |
| 製劑類別 | 單一成分 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 4 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-nevirapine-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**：肝衰竭、肝病、膽囊疾病、皮疹、慢性 C 型肝炎、C 型肝炎病毒感染、慢性 B 型肝炎病毒感染、橫紋肌溶解症、結節性筋膜炎、藥物性肝損傷、史蒂文斯-強生症候群 (Stevens-Johnson syndrome)、毒性表皮壞死症 (Lyell 症候群)。這些來自知識圖譜的關聯，並非仿單原文。
- **藥物交互作用**：共查得 100 筆交互作用，列出的皆為中度，包括 Rabeprazole、Bupropion、Aprepitant、Triamcinolone、Dexamethasone、Betamethasone、Budesonide、Clarithromycin、Saxagliptin、Eliglustat 等。Nevirapine 可誘導 CYP3A4/2B6，用藥時須留意併用藥物。

仿單的警語與禁忌資料尚未取得，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高（0.9985），但僅有 1 篇體外研究，且結果顯示 NNRTI 對 FIV 逆轉錄酶活性有限，機轉上不支持。
- 這是獸醫適應症，沒有臨床試驗，且 Nevirapine 具有肝毒性與嚴重皮膚反應等安全性疑慮。

**若要推進需要：**
- 取得 Nevirapine 的作用機轉資料與香港仿單的警語與禁忌資料
- 針對 FIV 逆轉錄酶進行更直接的體外活性驗證
- 若有意在獸醫領域發展，須評估貓的藥動學、劑量與安全性

---

### 補充：其他預測適應症

- **猿猴免疫缺乏病毒感染（TxGNN 分數 0.9985，L4，Hold）**：SIV 與 HIV-2 天然對 NNRTI 具抗藥性（RT 結合口袋的自然多型性），所以 Nevirapine 只作為帶有 HIV-1 RT 的嵌合病毒 (RT-SHIV) 動物模型中的研究工具，不是治療用途。
- **伴隨共濟失調步態、無語言與皮質白質減少的神經發育障礙（TxGNN 分數 0.9982，L5，Hold）**：無機轉關聯，也沒有臨床試驗或文獻，僅為模型預測。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: nevirapine prescribing information, Aurobindo Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f6c3eed-2a5d-46ed-9a7c-59715f338a15) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 4 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

