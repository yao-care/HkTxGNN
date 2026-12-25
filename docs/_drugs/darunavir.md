---
layout: default
title: Darunavir
parent: 僅模型預測 (L5)
nav_order: 247
evidence_level: L5
indication_count: 4
monitor_inn: "DARUNAVIR"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia"]
last_modified_at: 2026-11-24
description: "Darunavir：預測新適應症為Feline acquired immunodeficiency syndrome（證據等級 L5）。香港藥劑製品註冊：17 張（有效 17 張）"
---

# Darunavir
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

## Darunavir: Feline acquired immunodeficiency syndrome
{: .text-alpha }

## 一句話總結

Darunavir 是 HIV 蛋白酶抑制劑，知識圖譜中記錄的原適應症為 HIV 感染與愛滋病。
TxGNN 模型預測它可能對**猴免疫缺陷病毒感染 (Simian Immunodeficiency Virus Infection)** 有效，但目前僅有 **4 篇非人靈長類前臨床文獻**，且無任何臨床試驗，屬於研究假說階段。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Feline acquired immunodeficiency syndrome |
| TxGNN 預測分數 | 0.9997 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 17 張／共 17 張） |
| 許可證數 | 17 張（有效 17 張） |
| 建議決策 | Hold（列為研究問題） |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Darunavir 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Darunavir是一種HIV-1抗病毒藥物。[…] Darunavir是HIV-1蛋白酶抑制劑。它可選擇性抑制受感染細胞中HIV-1編碼之Gag-Pol多蛋白的切割，從而阻止成熟病毒顆粒的形成。」英文原文："Darunavir is an HIV-1 antiviral drug. […] Darunavir is an inhibitor of the HIV-1 protease. It selectively inhibits the cleavage of HIV-1 encoded Gag-Pol polyproteins in infected cells, thereby preventing the formation of mature virus particles."（[DailyMed: Prezista (darunavir) prescribing information, Janssen Products LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=814301f9-c990-46a5-b481-2879a521a16f)，版本日期 2025-08-29；查閱日期 2026-11-19）。已知 darunavir 為 HIV-1 蛋白酶抑制劑，其在 HIV 感染中的角色已廣為人知。

SIV 是與 HIV 親緣相近的慢病毒，其蛋白酶與 HIV 蛋白酶有一定相似性，因此 HIV 蛋白酶抑制劑可能作為猴子抗病毒療法的組成。但這屬於推論：檢索到的文獻是以多藥併用的抗反轉錄病毒療法（cART）為主，無法分離出 darunavir 單藥的貢獻。

需要注意，猴 SIV 模型本身是 HIV 研究的替代模型，因此對人類的新增再利用價值有限。TxGNN 的高分很可能反映的是與 HIV/AIDS 在網絡上的鄰近性，而非已驗證的活性。

另外三個預測（貓愛滋病、一種罕見神經發展障礙、已廢止的家族性複合型高脂血症）均無試驗與文獻支持，也沒有明確的機轉關聯，其中高脂血症反而與蛋白酶抑制劑常見的血脂異常副作用相衝突。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

下列文獻均為非人靈長類前臨床研究，以併用療法為主，並非 darunavir 單藥的直接研究。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [25033210](https://pubmed.ncbi.nlm.nih.gov/25033210/) | 2014 | 前臨床（獼猴） | PloS one | 在 SIV 感染的中國恆河猴中，研究 cART 併用 HDAC 抑制劑 SAHA 對病毒庫的影響 |
| [21505294](https://pubmed.ncbi.nlm.nih.gov/21505294/) | 2011 | 前臨床（猴） | AIDS | 金製劑 auranofin 併用 ART，可限制病毒庫，並在停藥後抑制病毒量 |
| [22737073](https://pubmed.ncbi.nlm.nih.gov/22737073/) | 2012 | 前臨床（獼猴） | PLoS pathogens | 高強度多藥 ART 可達長期病毒抑制，並限制猴愛滋模型中的病毒庫 |
| [26150024](https://pubmed.ncbi.nlm.nih.gov/26150024/) | 2016 | 前臨床（獼猴） | AIDS research and human retroviruses | 比較兩種共同配方的注射型 cART 方案在 SIV 感染獼猴中的效果 |

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑（張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表），以下列出部分主要許可證（資料中未提供劑型與核准適應症文字）。

<!-- review:begin hk-lic-20261124b-darunavir-1 -->

> **查核更正（2026-11-24）**：原文為「香港共有 17 張單一成分的有效許可證，以下列出 5 張主要許可證（資料中未提供劑型與核准適應症文字）。」。已更正：依衞生署藥物辦公室註冊名單的成分欄，含本藥成分的許可證包括單一成分與複方製劑；原句的單一成分／複方說法或張數跟註冊名單不符（舊報告依證據包以「;;」切成分，每張都算成單方）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124b-darunavir-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-58980 | PREZISTA TAB 600MG | 單一成分 | JOHNSON & JOHNSON (HONG KONG) LTD. | 有效 |
| HK-63272 | PREZISTA TABLETS 800MG | 單一成分 | JOHNSON & JOHNSON (HONG KONG) LTD. | 有效 |
| HK-66733 | DARUNAVIR SANDOZ TABLETS 800MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-67175 | DARUNAVIR KRKA TABLETS 600MG | 單一成分 | SINO PACIFIC PHARMA COMPANY LIMITED | 有效 |
| HK-66782 | DAVARINO TABLETS 600MG | 單一成分 | I & C (HONG KONG) LIMITED | 有效 |

上表列出其中 5 張（共 17 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-darunavir-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Darunavir 在資料中有 17 項註冊，其中 17 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | darunavir | 8 |
| 有效成分組合（註冊名單原文） | darunavir (as ethanolate) | 4 |
| 有效成分組合（註冊名單原文） | darunavir (as propylene glycolate) | 3 |
| 有效成分組合（註冊名單原文） | cobicistat; darunavir (as ethanolate) | 1 |
| 有效成分組合（註冊名單原文） | cobicistat; darunavir (as ethanolate); emtricitabine; tenofovir alafenamide (as fumarate) | 1 |
| 註冊證持有商 | JOHNSON & JOHNSON (HONG KONG) LTD. | 4 |
| 註冊證持有商 | SANDOZ HONG KONG LIMITED | 3 |
| 註冊證持有商 | LOTUS PHARMACEUTICAL HK LIMITED | 3 |
| 註冊證持有商 | I & C (HONG KONG) LIMITED | 3 |
| 註冊證持有商 | CHEMILL PHARMA LIMITED | 2 |
| 註冊證持有商 | 其餘 1 項 | 2 |
| 製劑類別 | 單一成分 | 15 |
| 製劑類別 | 複方 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 17 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-darunavir-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（非仿單內容）：肝衰竭、肝病、膽囊疾病、高血糖、肝硬化、糖尿病、糖尿病酮酸中毒、慢性 C 型肝炎、C 型肝炎、慢性 B 型肝炎、高三酸甘油脂血症、血友病。
- **藥物交互作用**：共查得 100 筆，以下為部分例子。
  - 重度：Cisapride。
  - 中度：降血糖藥（acarbose、metformin、pioglitazone、alogliptin、saxagliptin、canagliflozin、dapagliflozin、chlorpropamide）、皮質類固醇（hydrocortisone、dexamethasone、betamethasone、budesonide、triamcinolone）、clarithromycin、aprepitant。

其他警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 唯一有文獻的預測（SIV 感染）僅有前臨床併用療法研究，無法歸因於 darunavir，且動物模型本身即為 HIV 的替代模型，對人類的再利用價值有限。
- 其餘預測缺乏試驗、文獻與合理機轉，其中兩項（貓愛滋病、罕見神經發展障礙）超出人類再利用範疇或缺乏關聯，一項為已廢止的疾病概念。

**若要推進需要：**
- 取得 darunavir 的作用機轉資料與香港仿單的警語、禁忌內容。
- 若要驗證 SIV 方向，需有 darunavir 單藥或明確納入該藥的對照研究。
- 評估各預測疾病是否屬於人類用藥的合理再利用目標。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Prezista (darunavir) prescribing information, Janssen Products LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=814301f9-c990-46a5-b481-2879a521a16f) |
| 2026-11-24 | 「香港共有 17 張單一成分的有效許可證，以下列出 5 張主要許可證（資料中未提供」→「香港含本藥成分的許可證包括單一成分與複方製劑（張數與有效張數」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 17 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

