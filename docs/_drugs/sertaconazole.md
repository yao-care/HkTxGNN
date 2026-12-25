---
layout: default
title: Sertaconazole
parent: 僅模型預測 (L5)
nav_order: 809
drugbank_id: DB01153
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "Sertaconazole"
predicted_indications: ["ectothrix infectious disease", "endothrix infectious disease"]
description: "Sertaconazole：預測新適應症為Ectothrix infectious disease（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Sertaconazole
{: .fs-9 }

證據等級: **L5** | 預測適應症: **2** 個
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

## Sertaconazole: Ectothrix infectious disease
{: .text-alpha }

## 一句話總結

Sertaconazole 是咪唑類（imidazole）外用抗黴菌藥，原本用於足癬（tinea pedis）。
目前有 **0 個已登記臨床試驗**和 **20 篇文獻**支持這個方向，其中包含多項隨機對照比較研究。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Ectothrix infectious disease |
| TxGNN 預測分數 | 0.9959 |
| 證據等級 | L5（依已發表文獻判定，試驗階段與盲性未逐一確認，屬暫定） |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Proceed with Guardrails |

本報告以證據最完整的「體癬」為主要評估對象，其他預測見文末附表。

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Sertaconazole 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Sertaconazole nitrate 是一種唑類抗真菌藥。[…] Sertaconazole 為唑類抗真菌藥，可抑制真菌細胞色素 P-450 介導的 14 alpha-羊毛固醇去甲基酶。此酶的功能是將羊毛固醇轉化為麥角固醇。麥角固醇是真菌細胞膜的關鍵成分，缺乏此成分會使細胞質中的關鍵成分自細胞滲漏，從而導致真菌細胞損傷。」英文原文："Sertaconazole nitrate is an azole antifungal. […] Sertaconazole, an azole antifungal agent, inhibits fungal cytochrome P-450-mediated 14 alpha-lanosterol demethylase enzyme. This enzyme functions to convert lanosterol to ergosterol. Ergosterol is a key component of fungal cell membranes and lack of this component leads to fungal cell injury by leakage of key constituents in the cytoplasm from the cell."（[DailyMed: Ertaczo (sertaconazole nitrate) prescribing information, Coral Way Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6fa8dc4-2620-474e-a9b4-6657d9cbfa96)，版本日期 2026-04-07；查閱日期 2026-11-19）。根據文獻，Sertaconazole 是咪唑類抗黴菌藥，透過抑制麥角固醇（ergosterol）合成（抑制 lanosterol 14-α-demethylase）發揮作用。其苯并噻吩（benzothiophene）基團還能直接與真菌細胞壁的非固醇脂質結合，增加膜通透性，高濃度時可造成真菌死亡。

體癬與足癬同屬皮癬菌（dermatophyte）感染，致病菌相近，給藥途徑同為外用。機轉相同，因此預測在機轉上合理。這比較接近「適應症擴增」（label extension），而非真正跨疾病的藥物再利用。

多項隨機比較研究（對照 terbinafine、clotrimazole、butenafine、eberconazole 等）已在局部體癬與股癬中評估其療效與安全性。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

以下為與體癬或皮癬菌感染最相關的文獻（優先列出 RCT）：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [35068526](https://pubmed.ncbi.nlm.nih.gov/35068526/) | 2021 | RCT | Indian J Dermatol | Eberconazole 與 Sertaconazole 用於局部皮癬感染的療效與安全性比較 |
| [24249898](https://pubmed.ncbi.nlm.nih.gov/24249898/) | 2013 | RCT | Indian J Dermatol | Terbinafine 1% 與 Sertaconazole 2% 乳膏用於體癬與股癬的比較試驗 |
| [18039020](https://pubmed.ncbi.nlm.nih.gov/18039020/) | 2007 | RCT | Am J Clin Dermatol | 2% 溶液與乳膏劑型用於體癬、趾間足癬或相應念珠菌病的比較；結論為安全有效 |
| [25386455](https://pubmed.ncbi.nlm.nih.gov/25386455/) | 2014 | RCT | J Clin Diagn Res | Sertaconazole 與 Clotrimazole 治療體癬的比較 |
| [24249897](https://pubmed.ncbi.nlm.nih.gov/24249897/) | 2013 | RCT | Indian J Dermatol | 2% Sertaconazole 與 1% Butenafine 在皮膚癬感染的開放標籤比較（含成本效益） |
| [17121064](https://pubmed.ncbi.nlm.nih.gov/17121064/) | 2006 | RCT | Cutis | 兩項雙盲、載體對照研究（383 人隨機分組），足癬 4 週黴菌學治癒率達 70.3%（針對原適應症） |
| [30409926](https://pubmed.ncbi.nlm.nih.gov/30409926/) | 2019 | 隨機雙盲試驗 | Indian J Dermatol Venereol Leprol | Amorolfine 0.25% 與 Sertaconazole 2% 乳膏用於局限性皮癬 |
| [28066103](https://pubmed.ncbi.nlm.nih.gov/28066103/) | 2016 | 隨機觀察者盲 | Indian J Pharmacol | 每日一次 Sertaconazole 與 Terbinafine 用於局部皮癬的比較 |
| [34760651](https://pubmed.ncbi.nlm.nih.gov/34760651/) | 2021 | 隨機開放標籤 | Perspect Clin Res | Sertaconazole 與 Luliconazole 乳膏在皮癬的療效、安全與成本效益比較 |
| [19275277](https://pubmed.ncbi.nlm.nih.gov/19275277/) | 2009 | Review | Drugs | 在皮膚科與婦科淺部黴菌症的使用回顧；歐盟適應症涵蓋體癬、股癬、足癬等，美國僅核准足癬 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-50619 | ZALAIN CREAM 2% | 單一成分 | LEON MEDICAL SUPPLIES LIMITED | 有效 |
| HK-51145 | ZALAIN VAGINAL SUPP 300MG | 單一成分 | LEON MEDICAL SUPPLIES LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證均為單方，持有人為 LEON MEDICAL SUPPLIES LIMITED。

<!-- review:begin hk-lic-20261201s-sertaconazole-1 -->

> **查核更正（2026-12-01）**：原文為「兩張許可證均為單方、有效，持有人為 LEON MEDICAL SUPPLIES LIMITED。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-sertaconazole-1 -->

---

<!-- review:begin hk-lf-20261225-sertaconazole-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Sertaconazole 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | sertaconazole nitrate | 2 |
| 註冊證持有商 | LEON MEDICAL SUPPLIES LIMITED | 2 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-sertaconazole-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。目前未查得藥物交互作用資料。

---

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 體癬與已核准的足癬同屬皮癬菌感染，機轉與外用途徑相同，且有多項隨機對照比較研究支持。
- 但現有研究多為小型、開放標籤、以活性藥物對照的研究，集中於少數地區，且無登記試驗。

**若要推進需要：**
- 取得 DrugBank 作用機轉資料與香港仿單（警語、禁忌）。
- 確認各研究的試驗階段、盲性與樣本數，必要時重新評估證據等級。
- 確認香港許可證核准的適應症範圍（目前未提供）。

---

## 附錄：其他預測適應症概覽

| 預測適應症 | TxGNN 分數 | 證據等級 | 建議 | 備註 |
|-----------|-----------|---------|------|------|
| 外毛癬、內毛癬、Majocchi 肉芽腫、深部癬 | 99.37–0.9959 | L5 | Hold | 無臨床證據；毛囊或深部感染通常需全身治療 |

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Ertaczo (sertaconazole nitrate) prescribing information, Coral Way Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6fa8dc4-2620-474e-a9b4-6657d9cbfa96) |
| 2026-12-01 | 「兩張均單方、有效」→「上表所列均為單方」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

