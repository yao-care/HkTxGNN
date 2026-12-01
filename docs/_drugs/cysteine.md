---
layout: default
title: Cysteine
parent: 僅模型預測 (L5)
nav_order: 239
evidence_level: L5
indication_count: 7
monitor_inn: "CYSTEINE"
predicted_indications: ["dry eye syndrome", "closed-angle glaucoma", "nasal cavity disease", "acute laryngopharyngitis", "pharyngitis", "exercise-induced malignant hyperthermia", "angle-closure glaucoma"]
last_modified_at: 2026-11-24
description: "Cysteine：預測新適應症為乾眼症 (dry eye syndrome)（證據等級 L5）。原適應症：本地資料未記錄核准適應症"
---

# Cysteine
{: .fs-9 }

證據等級: **L5** | 預測適應症: **7** 個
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

## Cysteine：胺基酸類藥物 → 乾眼症 (dry eye syndrome)
{: .text-alpha }

## 一句話總結

Cysteine（半胱胺酸）是含硫醇基的胺基酸，也是穀胱甘肽的前驅物。
TxGNN 模型預測它可能對**乾眼症 (dry eye syndrome)** 有效，
但目前**沒有臨床試驗**，文獻多為製劑或相關化合物的前臨床研究，並未直接證明 cysteine 本身可治療乾眼症。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地資料未記錄核准適應症 |
| 預測新適應症 | 乾眼症 (dry eye syndrome) |
| TxGNN 預測分數 | 0.9998 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 5 張／共 5 張） |
| 許可證數 | 5 張（有效 5 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Cysteine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「內源性半胱胺酸（cysteine）是經由轉硫途徑，由胱硫醚酶（cystathionase）催化甲硫胺酸合成而來，並作為麩胱甘肽及牛磺酸的前驅受質。ELCYS ® 可為需要腸外營養（PN）且因胱硫醚酶活性不足或缺乏而無法合成足量半胱胺酸的患者，向全身循環提供半胱胺酸。」英文原文："Endogenous cysteine is synthesized from methionine by the enzyme, cystathionase, via the trans-sulfuration pathway, and serves as a precursor substrate for both glutathione and taurine. ELCYS ® provides cysteine to the systemic circulation of patients who require PN and cannot synthesize adequate quantities of cysteine due to insufficient or deficient cystathionase activity."（[DailyMed: Elcys (cysteine hydrochloride) prescribing information, Exela Pharma Sciences, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=52317b38-b2e6-4a1c-b5b0-43cada0d205e)，版本日期 2026-04-09；查閱日期 2026-11-19）。Cysteine 屬含硫醇基的胺基酸，是穀胱甘肽的前驅物，理論上具抗氧化、清除活性氧 (ROS) 的潛力。

乾眼症的病理與過量 ROS 及 NLRP3 發炎體所致的淚腺與眼表損傷有關，因此抗氧化作用在機轉上有合理性。

不過，檢索到的文獻中，cysteine 多半是製劑的組成材料（例如硫醇化幾丁聚醣、L-半胱胺酸修飾載體可增加黏附性），或是相關化合物（例如釋放 H2S 的過硫化物前驅藥）。這些研究都不是 cysteine 本身用於乾眼症的證據。因此，儘管機轉上說得通，仍屬假說階段。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

下列文獻均為前臨床、機轉或製劑研究，並未直接以 cysteine 治療乾眼症。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [40123221](https://pubmed.ncbi.nlm.nih.gov/40123221/) | 2025 | 前臨床製劑研究 | Advanced Materials | 過氧化氫酶與半胱胺酸修飾幾丁聚醣自組裝成滴眼奈米製劑，針對 ROS 治療乾眼 |
| [36581034](https://pubmed.ncbi.nlm.nih.gov/36581034/) | 2023 | 前臨床製劑研究 | Int J Biol Macromol | 硫酸軟骨素與 L-半胱胺酸結合物修飾脂質載體，改善角膜滯留與穿透 |
| [41485487](https://pubmed.ncbi.nlm.nih.gov/41485487/) | 2026 | 前臨床 | J Control Release | 超氧陰離子反應型過硫化物前驅藥用於乾眼症 |
| [26606856](https://pubmed.ncbi.nlm.nih.gov/26606856/) | 2015 | 製劑研究 | Ther Deliv | 玻尿酸與半胱胺酸乙酯結合，作為黏附型潤滑劑 |
| [24993428](https://pubmed.ncbi.nlm.nih.gov/24993428/) | 2014 | Review | J Control Release | 硫醇化聚合物 (thiomers) 的黏膜黏附特性回顧 |
| [31028759](https://pubmed.ncbi.nlm.nih.gov/31028759/) | 2019 | Review | Adv Drug Deliv Rev | 硫醇化聚合物的結構與應用回顧 |
| [25701684](https://pubmed.ncbi.nlm.nih.gov/25701684/) | 2015 | 機轉研究 | Exp Eye Res | ROS 活化 NLRP3 發炎體在乾眼患者與角膜上皮細胞中引發發炎 |
| [24836981](https://pubmed.ncbi.nlm.nih.gov/24836981/) | 2014 | 前臨床機轉研究 | Exp Eye Res | ROS 活化 NLRP3 發炎體誘發小鼠乾眼 |
| [36626177](https://pubmed.ncbi.nlm.nih.gov/36626177/) | 2023 | 前臨床機轉研究 | Invest Ophthalmol Vis Sci | AQP5 缺乏加劇淚腺 ROS/NLRP3 介導的細胞焦亡 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-58960 | HAKUBI WHITE C TAB | 複方 | SATO PHARMACEUTICAL (HK) CO LTD | 有效 |
| HK-36470 | VAMINOLACT I.V. SOLUTION | 複方 | FRESENIUS KABI HONG KONG LIMITED | 有效 |
| HK-65813 | NUMETA G13% E PRETERM EMULSION FOR INFUSION 300ML | 複方 | BAXTER HEALTHCARE LIMITED | 有效 |
| HK-65811 | NUMETA G16% E EMULSION FOR INFUSION 500ML | 複方 | BAXTER HEALTHCARE LIMITED | 有效 |
| HK-65812 | NUMETA G19% E EMULSION FOR INFUSION 1000ML | 複方 | BAXTER HEALTHCARE LIMITED | 有效 |

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗，文獻僅為製劑或相關化合物的前臨床研究，沒有直接研究 cysteine 治療乾眼症，證據等級為 L5。
- 本地許可證皆為輸注液或口服複方類產品，且無核准適應症文字，無法支持眼部使用的可行性。

**若要推進需要：**
- 補充 cysteine 本身（而非衍生物或載體材料）在乾眼症動物模型的療效資料
- 評估眼用劑型與給藥途徑的可行性及局部安全性
- 取得詳細作用機轉資料
- 取得原廠仿單的警語、禁忌與藥物交互作用資訊

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Elcys (cysteine hydrochloride) prescribing information, Exela Pharma Sciences, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=52317b38-b2e6-4a1c-b5b0-43cada0d205e) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

