---
layout: default
title: Formoterol Fumarate
parent: 僅模型預測 (L5)
nav_order: 475
evidence_level: L5
indication_count: 2
drugbank_id: DB00983
monitor_inn: "Formoterol"
predicted_indications: ["respiratory malformation", "Rienhoff syndrome"]
last_modified_at: 2026-12-22
description: "Formoterol Fumarate：預測新適應症為呼吸道畸形 (respiratory malformation)（證據等級 L5）。香港藥劑製品註冊：16 張（有效 16 張）"
---

# Formoterol Fumarate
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

## Formoterol Fumarate: 呼吸道畸形 (respiratory malformation)
{: .text-alpha }

## 一句話總結

Formoterol Fumarate 是長效 β2 腎上腺素受體促效劑，目前在香港僅以複方吸入劑形式上市。
TxGNN 模型預測它可能對**呼吸道畸形 (respiratory malformation)** 有效，但目前**沒有相關臨床試驗**，所列文獻也未直接研究此疾病，因此證據相當薄弱。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 呼吸道畸形 (respiratory malformation) |
| TxGNN 預測分數 | 0.9992 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 16 張／共 16 張） |
| 許可證數 | 16 張（有效 16 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Formoterol Fumarate 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Formoterol fumarate 是一種長效型 beta 2 -腎上腺素受體致效劑（beta 2 -致效劑）。吸入的 formoterol fumarate 在肺部發揮局部作用，作為支氣管擴張劑。體外研究顯示，formoterol 對 beta 2 -受體的致效活性比對 beta 1 -受體高出 200 倍以上。」英文原文："Formoterol fumarate is a long-acting, beta 2 -adrenergic receptor agonist (beta 2 -agonist). Inhaled formoterol fumarate acts locally in the lung as a bronchodilator. In vitro studies have shown that formoterol has more than 200-fold greater agonist activity at beta 2 -receptors than at beta 1 -receptors."（[DailyMed: Formoterol Fumarate Inhalation Solution (formoterol fumarate dihydrate) prescribing information, Ritedose Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d9bf685-8886-4865-834b-2748af124b79)，版本日期 2025-12-10；查閱日期 2026-12-22）。就已知的藥理特性而言，Formoterol 是長效 β2 促效劑，透過提高細胞內 cAMP 使支氣管平滑肌放鬆，可緩解氣道阻塞症狀。

但呼吸道畸形是結構發育上的缺陷，沒有證據顯示 β2 促效劑能改變這類結構異常。0.9992 的高分較可能反映模型網路中與呼吸系統疾病術語的鄰近性，並非已被驗證的治療關聯。

即使有益處，也最多是針對繼發性氣道高反應或氣道阻塞的症狀處理，而不是矯正畸形本身。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

下列文獻皆未直接研究呼吸道畸形，多數針對氣喘、慢性阻塞性肺病（COPD）等 Formoterol 既有的阻塞性氣道用途，僅供背景參考。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [35115339](https://pubmed.ncbi.nlm.nih.gov/35115339/) | 2022 | RCT | Eur Respir J | 成人氣喘重複使用 budesonide/formoterol 與 salbutamol 的支氣管擴張與全身性副作用比較 |
| [14738234](https://pubmed.ncbi.nlm.nih.gov/14738234/) | 2004 | RCT | Eur Respir J | Formoterol 可保護氣喘患者免受血小板活化因子引起的效應 |
| [22541245](https://pubmed.ncbi.nlm.nih.gov/22541245/) | 2012 | RCT | J Allergy Clin Immunol | 非裔氣喘患者使用 budesonide/formoterol 吸入劑的長期安全性 |
| [40840693](https://pubmed.ncbi.nlm.nih.gov/40840693/) | 2026 | RCT | J Am Pharm Assoc | 統合分析比較 budesonide/glycopyrrolate/formoterol 與 glycopyrrolate/formoterol 用於 COPD 的安全性與療效 |
| [20528601](https://pubmed.ncbi.nlm.nih.gov/20528601/) | 2010 | Review | J Asthma | 回顧 Symbicort 加壓定量吸入劑用於持續性氣喘的療效與安全性 |
| [24842803](https://pubmed.ncbi.nlm.nih.gov/24842803/) | 2014 | Review | Prog Neuropsychopharmacol Biol Psychiatry | 唐氏症認知功能障礙的神經傳導物質相關治療策略 |
| [35034195](https://pubmed.ncbi.nlm.nih.gov/35034195/) | 2022 | Cohort | Eur J Appl Physiol | COPD 患者睡眠期間呼吸機械異常的代償反應 |
| [37691104](https://pubmed.ncbi.nlm.nih.gov/37691104/) | 2023 | Case series | J Med Case Rep | 長期新冠患者的小氣道疾病個案追蹤 |
| [41686546](https://pubmed.ncbi.nlm.nih.gov/41686546/) | 2026 | Case report | Medicine | 肺癌術後患者的裂褶菌相關過敏性支氣管肺黴菌病個案與文獻回顧 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-49175 | SYMBICORT TURBUHALER 80/4.5MCG/DOSE | 複方 | ASTRAZENECA HONG KONG LIMITED | 有效 |
| HK-49176 | SYMBICORT TURBUHALER 160/4.5MCG/DOSE | 複方 | ASTRAZENECA HONG KONG LIMITED | 有效 |
| HK-51625 | SYMBICORT TURBUHALER 320/9MCG/DOSE | 複方 | ASTRAZENECA HONG KONG LIMITED | 有效 |
| HK-60617 | VANNAIR PRESSURIZED METERED-DOSE INHALER 160/4.5MCG/DOSE | 複方 | ASTRAZENECA HONG KONG LIMITED | 有效 |
| HK-60618 | VANNAIR PRESSURIZED METERED-DOSE INHALER 80/4.5MCG/DOSE | 複方 | ASTRAZENECA HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 16 張）。

<!-- licenses:end -->

香港目前有 Formoterol 的有效許可證，皆為含 Formoterol 的複方吸入劑，包括 Symbicort、Foster、Flutiform、Vannair、Duaklir、Trimbow 與 Breztri 等產品。這些許可證僅代表複方產品的上市狀況，不能用來說明單一成分 Formoterol 的核准或上市情形。

---

## 安全性考量

安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗或文獻直接研究呼吸道畸形，證據等級僅能判定為 L5。
- 呼吸道畸形屬結構性發育缺陷，β2 促效劑的支氣管擴張機轉無法解釋對畸形本身的療效。

**若要推進需要：**
- 補充 Formoterol 的作用機轉資料，並釐清其與呼吸道畸形的機轉連結
- 取得直接針對呼吸道畸形或其繼發性氣道症狀的臨床或前臨床研究
- 取得香港仿單的警語與禁忌資料，進行安全性篩選
- 釐清目標族群（如兒童或新生兒）的劑型與給藥途徑是否可行

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Formoterol Fumarate Inhalation Solution (formoterol fumarate dihydrate) prescribing information, Ritedose Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d9bf685-8886-4865-834b-2748af124b79) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Formoterol Fumarate Inhalation Solution (formoterol fumarate dihydrate) prescribing information, Ritedose Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d9bf685-8886-4865-834b-2748af124b79) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

