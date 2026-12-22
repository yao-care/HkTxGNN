---
layout: default
title: Pentobarbital Sodium
parent: 僅模型預測 (L5)
nav_order: 800
evidence_level: L5
indication_count: 9
drugbank_id: DB00312
monitor_inn: "Pentobarbital"
predicted_indications: ["obesity disorder", "manic bipolar affective disorder", "hypervitaminosis", "proximal 16p11.2 microdeletion syndrome", "obsolete hypertelorism (disease)", "major affective disorder", "frontorhiny", "monogenic obesity", "trichotillomania"]
last_modified_at: 2026-12-22
description: "Pentobarbital Sodium：預測新適應症為肥胖症 (obesity disorder)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Pentobarbital Sodium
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

## Pentobarbital Sodium: 肥胖症 (obesity disorder)
{: .text-alpha }

## 一句話總結

Pentobarbital Sodium 是巴比妥類鎮靜藥物，屬於中樞神經抑制劑。
TxGNN 模型預測它可能對**肥胖症 (obesity disorder)** 有效，
但目前**沒有臨床試驗**，檢索到的 20 篇文獻皆為動物或基礎研究，且多半只是把 pentobarbital 當作麻醉劑使用，並未直接檢驗其治療肥胖的效果。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 肥胖症 (obesity disorder) |
| TxGNN 預測分數 | 0.9999 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Pentobarbital Sodium 作用機轉（非官方翻譯）：「GABA-A受體；陰離子通道正向異位調節劑」。英文原文："GABA-A receptor; anion channel positive allosteric modulator"（[ChEMBL CHEMBL448 (pentobarbital): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL448)，CC BY-SA 3.0；查閱日期 2026-12-22）。根據已知的藥理分類，pentobarbital 是巴比妥類藥物，作用為增強 GABA-A 受體的抑制性訊號，產生鎮靜與中樞神經抑制效果。

目前沒有直接證據顯示這種機轉可以減輕體重或改善肥胖。檢索到的文獻主要探討肥胖的生物學，例如下視丘對脂肪與攝食的調控、瘦素類似物、高脂飲食模型、胰島素代謝等。這些研究多半在 pentobarbital 麻醉下進行，其出現在文獻中很可能只是實驗操作上的附帶使用，並非治療證據。

因此，儘管 TxGNN 分數很高（0.9999），這只是模型的計算預測，並未獲得臨床資料支持，也未建立明確的機轉連結。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

以下為檢索到的代表性文獻，全部屬於前臨床或基礎研究，未直接評估 pentobarbital 治療肥胖：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [7649094](https://pubmed.ncbi.nlm.nih.gov/7649094/) | 1995 | 前臨床 | Endocrinology | 在 pentobarbital 麻醉下，測量 Zucker 瘦鼠與肥胖鼠的胰島素周轉 |
| [34072024](https://pubmed.ncbi.nlm.nih.gov/34072024/) | 2021 | 前臨床 | Molecules | 巴西堅果種子萃取物可降低小鼠焦慮行為、血脂與體重；萃取物可增強 pentobarbital 誘發的睡眠 |
| [2674924](https://pubmed.ncbi.nlm.nih.gov/2674924/) | 1989 | 前臨床 | Poultry Science | 下視丘基底內側病灶造成家禽肥胖與攝食增加 |
| [28347670](https://pubmed.ncbi.nlm.nih.gov/28347670/) | 2017 | 前臨床 | Brain Research | 合成瘦素類似肽在小鼠下視丘的分布 |
| [19321699](https://pubmed.ncbi.nlm.nih.gov/19321699/) | 2009 | 前臨床 | Am J Physiol Regul Integr Comp Physiol | 高脂飲食兔的腎臟對腎交感神經刺激的反應改變 |
| [9145938](https://pubmed.ncbi.nlm.nih.gov/9145938/) | 1997 | 前臨床 | Physiol Behav | 腹內側下視丘病灶降低大鼠進食後的產熱 |
| [1427611](https://pubmed.ncbi.nlm.nih.gov/1427611/) | 1992 | 前臨床 | Horm Metab Res | 遺傳性肥胖 Zucker 大鼠的糖苷酶活性變化 |
| [29812987](https://pubmed.ncbi.nlm.nih.gov/29812987/) | 2018 | 前臨床 | Am J Physiol Endocrinol Metab | 高脂飲食改變小鼠骨骼肌粒線體蛋白質體 |
| [11172479](https://pubmed.ncbi.nlm.nih.gov/11172479/) | 2001 | 前臨床 | Metabolism | 口服尼古丁降低肥胖大鼠脂肪組織的 TNF-α 表現 |
| [39563316](https://pubmed.ncbi.nlm.nih.gov/39563316/) | 2024 | 前臨床 | Cardiovasc Diabetol | Lipoxin A4 改善糖尿病相關心臟重塑與功能 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-33177 | DORMINAL INJ 20% (VET) | 單一成分 | ALFAMEDIC LIMITED | 有效 |

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗，文獻也沒有直接檢驗 pentobarbital 對肥胖的療效，因此證據等級僅為 L5，僅有模型預測。
- 巴比妥類藥物存在呼吸抑制、依賴性、過量致死性及肝酵素誘導等安全顧慮，而肥胖屬長期治療，風險效益難以成立。此外，目前香港登記的產品為獸醫用注射劑。

**若要推進需要：**
- 取得 pentobarbital 作用機轉的詳細資料，並釐清其與能量代謝、食慾調控之間是否有合理連結
- 取得香港仿單的警語與禁忌資料，完成安全性篩查
- 以直接檢驗 pentobarbital 治療肥胖的前臨床研究，取代以其作為麻醉劑的間接文獻
- 在有可信的機轉與動物證據前，不建議投入臨床開發

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL448 (pentobarbital): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL448) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL448 (pentobarbital): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL448) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

