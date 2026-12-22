---
layout: default
title: Flecainide Acetate
parent: 僅模型預測 (L5)
nav_order: 449
evidence_level: L5
indication_count: 9
drugbank_id: DB01195
monitor_inn: "Flecainide"
predicted_indications: ["stroke disorder", "sick sinus syndrome 2, autosomal dominant", "ABri amyloidosis", "sarcoglycanopathy", "Wildervanck syndrome", "macrocephaly, dysmorphic facies, and psychomotor retardation", "duodenal obstruction", "cerebrovascular disorder", "nephrogenic syndrome of inappropriate antidiuresis"]
last_modified_at: 2026-12-22
description: "Flecainide Acetate：預測新適應症為中風 (stroke disorder)（證據等級 L5）。香港藥劑製品註冊：6 張（有效 6 張）"
---

# Flecainide Acetate
{: .fs-9 }

證據等級: **L5** | 預測適應症: **9** 個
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

## Flecainide Acetate: 中風 (stroke disorder)
{: .text-alpha }

## 一句話總結

Flecainide Acetate 是一種 Ic 類鈉離子通道（Nav1.5）阻斷劑，臨床上用於心房顫動與心房撲動等心律不整的節律控制。
TxGNN 模型預測它可能對**中風 (stroke disorder)** 有效，
目前有 **1 個臨床試驗**和 **多篇心律不整相關文獻**，但沒有任何研究直接以中風本身作為療效終點。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 中風 (stroke disorder) |
| TxGNN 預測分數 | 0.9991 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 6 張／共 6 張） |
| 許可證數 | 6 張（有效 6 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Flecainide Acetate 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Flecainide具有局部麻醉活性，屬於膜穩定性（第1類）抗心律不整藥物；其電生理作用具有IC類抗心律不整藥物的特徵。電生理學 在人體中，flecainide會使心臟各部位的心內傳導呈劑量相關性減緩，其中對希氏-浦金埃氏系統（H-V傳導）的影響最大。」英文原文："Flecainide has local anesthetic activity and belongs to the membrane stabilizing (Class 1) group of antiarrhythmic agents; it has electrophysiologic effects characteristic of the IC class of antiarrhythmics. Electrophysiology In man, flecainide produces a dose-related decrease in intracardiac conduction in all parts of the heart with the greatest effect on the His-Purkinje system (H-V conduction)."（[DailyMed: flecainide acetate prescribing information, Amneal Pharmaceuticals of New York LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee9595d5-08a1-4529-9215-ddc3c7f929c4)，版本日期 2026-06-11；查閱日期 2026-12-22）。已知 Flecainide 屬於 Ic 類抗心律不整藥，作用於心臟鈉離子通道，用於抑制心房的異常電活動。

它與中風的關聯是間接的：心房顫動是心源性栓塞性中風的重要危險因子，若能有效維持竇性心律，理論上可能降低心房血栓形成與栓塞性中風的風險。但這是透過控制心律不整達成的間接效果，並不代表藥物能治療中風本身，也不代表能改善中風後的神經功能。

TxGNN 的高分是電腦模型的計算結果，很可能反映了「心房顫動—中風」的關聯，並非臨床證實。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT05213104](https://clinicaltrials.gov/study/NCT05213104) | Phase 3 | 進行中（已停止招募） | 186 | 評估 Flecainide 能否降低卵圓孔未閉（PFO）封堵術後的心房心律不整或心搏過速風險；主要終點為心律不整，而非中風，目前尚無結果 |

## 文獻證據

下列文獻皆針對心房顫動等心律不整的治療，並非直接研究中風。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [25820938](https://pubmed.ncbi.nlm.nih.gov/25820938/) | 2015 | 系統性回顧 | Cochrane Database Syst Rev | 心房顫動電復律後，以抗心律不整藥物維持竇性心律 |
| [22592700](https://pubmed.ncbi.nlm.nih.gov/22592700/) | 2012 | 系統性回顧 | Cochrane Database Syst Rev | 同上主題的早期版本，探討藥物對死亡率與臨床結果的影響 |
| [38828867](https://pubmed.ncbi.nlm.nih.gov/38828867/) | 2024 | 系統性回顧 | Cochrane Database Syst Rev | 心房顫動、撲動與心房心搏過速的電與藥物復律之網絡統合分析 |
| [38702961](https://pubmed.ncbi.nlm.nih.gov/38702961/) | 2024 | RCT 次分析 | Europace | EAST-AFNET 4 試驗中，鈉通道阻斷劑（Flecainide、Propafenone）作為早期節律控制的長期安全性與療效 |
| [41152878](https://pubmed.ncbi.nlm.nih.gov/41152878/) | 2025 | 世代研究 | BMC Med | 直接口服抗凝血劑與具交互作用的抗心律不整藥物併用，與中風及出血風險 |
| [38551548](https://pubmed.ncbi.nlm.nih.gov/38551548/) | 2024 | 研究 | JACC Clin Electrophysiol | Ic 類藥物抑制非缺血性心肌病患者的早期心室收縮 |
| [37676022](https://pubmed.ncbi.nlm.nih.gov/37676022/) | 2024 | 回顧 | J Cardiovasc Electrophysiol | 抗心律不整藥物在早期心室收縮誘發心肌病中的角色 |
| [35114252](https://pubmed.ncbi.nlm.nih.gov/35114252/) | 2022 | 機轉研究 | J Mol Cell Cardiol | 心房鈉通道的生物物理特性使 Flecainide 在心房更有效 |
| [39077579](https://pubmed.ncbi.nlm.nih.gov/39077579/) | 2023 | 回顧 | Rev Cardiovasc Med | 妊娠期心房顫動的處置挑戰 |
| [25430048](https://pubmed.ncbi.nlm.nih.gov/25430048/) | 2014 | 回顧 | BMJ Clin Evid | 急性發作心房顫動的處置 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-24395 | TAMBOCOR TAB 100MG | 單一成分 | INOVA PHARMACEUTICALS (HONG KONG) LIMITED | 有效 |
| HK-56061 | APO-FLECAINIDE TAB 100MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-56748 | VICK-FLECAINIDE TAB 100MG | 單一成分 | VICKMANS LABORATORIES LTD | 有效 |
| HK-60853 | TAMBOCOR CR CAP 100MG | 單一成分 | INOVA PHARMACEUTICALS (HONG KONG) LIMITED | 有效 |
| HK-60854 | TAMBOCOR CR CAP 200MG | 單一成分 | INOVA PHARMACEUTICALS (HONG KONG) LIMITED | 有效 |

上表列出其中 5 張（共 6 張）。

<!-- licenses:end -->

## 安全性考量

- **心臟結構疾病風險**：Flecainide 在結構性或缺血性心臟病患者中有致心律不整風險（CAST 試驗），而這類情況在中風族群中相當常見，是推進此方向的首要護欄。
- **藥物交互作用**：文獻提示抗心律不整藥物與直接口服抗凝血劑（DOAC）併用時可能有交互作用，需特別留意。
- **Brugada 型態**：文獻有 Flecainide 過量造成 Brugada 心電圖型態的個案報告。

其餘安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
沒有任何已登記的試驗或文獻直接以中風本身為研究對象，唯一的 Phase 3 試驗終點是 PFO 封堵術後的心律不整，屬間接證據，因此證據等級僅能判定為 L5。Flecainide 在結構性心臟病族群有明確的安全疑慮，而中風患者常見此類病況。

**若要推進需要：**
- 取得 NCT05213104 的結果，並確認其是否包含中風或栓塞事件的次要終點
- 設計直接以中風或心源性栓塞事件為終點的研究
- 補充作用機轉資料與香港仿單的警語、禁忌症
- 制定篩選排除結構性或缺血性心臟病患者的安全監測計畫，並評估與抗凝血劑併用的風險

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: flecainide acetate prescribing information, Amneal Pharmaceuticals of New York LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee9595d5-08a1-4529-9215-ddc3c7f929c4) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: flecainide acetate prescribing information, Amneal Pharmaceuticals of New York LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee9595d5-08a1-4529-9215-ddc3c7f929c4) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

