---
layout: default
title: Ampicillin Trihydrate
parent: 僅模型預測 (L5)
nav_order: 67
evidence_level: L5
indication_count: 9
drugbank_id: DB00415
monitor_inn: "Ampicillin"
predicted_indications: ["laryngitis", "Ureaplasma urethritis", "chronic rhinosinusitis", "chronic ethmoidal sinusitis", "gingivitis", "paranasal sinus neoplasm (disease)", "bacterial arthritis", "conjunctivitis", "pericoronitis"]
last_modified_at: 2026-12-22
description: "Ampicillin Trihydrate：預測新適應症為喉炎 (laryngitis)（證據等級 L5）。香港藥劑製品註冊：32 張（有效 31 張）"
---

# Ampicillin Trihydrate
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

## Ampicillin Trihydrate: 喉炎 (laryngitis)
{: .text-alpha }

## 一句話總結

Ampicillin Trihydrate 是一種胺基青黴素類抗生素，在香港有多張有效許可證。
TxGNN 模型預測它可能對**喉炎 (laryngitis)** 有效。
目前**沒有登記的臨床試驗**，只有 **20 篇間接相關的文獻**，多為會厭炎、喉膿腫等相關病況的病例報告與回顧性分析，沒有直接以喉炎為對象的研究。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 喉炎 (laryngitis) |
| TxGNN 預測分數 | 0.9997 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 31 張／共 32 張） |
| 許可證數 | 32 張（有效 31 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ampicillin Trihydrate 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Ampicillin 對處於活躍繁殖期的敏感細菌所具有的殺菌作用與 penicillin 相似。其作用是透過抑制細胞壁生物合成，進而導致細菌死亡。」英文原文："Ampicillin is similar to penicillin in its bactericidal action against susceptible bacteria during the stage of active multiplication. It acts through the inhibition of cell wall biosynthesis that leads to the death of the bacteria."（[DailyMed: ampicillin prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4134cd79-c895-4e6e-b1d5-8e01c38bf2d1)，版本日期 2026-07-27；查閱日期 2026-12-22）。Ampicillin 屬於 β-內醯胺類（青黴素類）抗生素，一般認為透過干擾細菌細胞壁合成而殺菌，對部分革蘭氏陽性與陰性菌有效。

喉炎有時由細菌感染引起，與會厭炎、喉部膿瘍等上呼吸道感染在病原菌上有重疊。文獻顯示，早年會厭炎常由 B 型流感嗜血桿菌引起，ampicillin 曾是標準用藥。但同時也有 ampicillin 抗藥菌株出現的報告，例如 1977 年約 18.7% 的病例出現抗藥。這說明該藥在相關感染中有過使用歷史，也說明它的適用性受抗藥性限制。

多數喉炎病例為病毒性或非感染性，抗生素未必適用。模型分數高，並不代表臨床上已證實有效。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

下列文獻皆未直接評估 ampicillin 治療喉炎的療效，僅為相關喉部、上呼吸道感染的背景資料。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [35923122](https://pubmed.ncbi.nlm.nih.gov/35923122/) | 2023 | 病例報告與回顧 | Ann Otol Rhinol Laryngol | 未控制糖尿病患者的自發性喉膿瘍病例，並回顧現代文獻 |
| [34986973](https://pubmed.ncbi.nlm.nih.gov/34986973/) | 2023 | 病例報告與文獻回顧 | Auris Nasus Larynx | COVID-19 引起的急性會厭炎（喉炎的一種表現） |
| [2603419](https://pubmed.ncbi.nlm.nih.gov/2603419/) | 1989 | 病例系列 | West J Med | 9 名成人急性會厭炎，4 人需插管，多數首診被誤診 |
| [3322611](https://pubmed.ncbi.nlm.nih.gov/3322611/) | 1987 | 回顧性分析 | Clin Otolaryngol | 19 例成人會厭炎的細菌學與治療原則 |
| [3290661](https://pubmed.ncbi.nlm.nih.gov/3290661/) | 1988 | 回顧性分析 | Monatsschr Kinderheilkd | 27 名兒童會厭炎，ampicillin 抗藥的 B 型流感嗜血桿菌出現，治療策略因此調整 |
| [7010270](https://pubmed.ncbi.nlm.nih.gov/7010270/) | 1980 | 病例系列 | Otolaryngol Head Neck Surg | 53 名兒童會厭炎，ampicillin 抗藥率約 18.7%，改併用 chloramphenicol |
| [3977063](https://pubmed.ncbi.nlm.nih.gov/3977063/) | 1985 | 回顧性分析 | Anaesth Intensive Care | 161 名兒童會厭炎，以氣道處置為重點 |
| [41536375](https://pubmed.ncbi.nlm.nih.gov/41536375/) | 2025 | 病例報告 | Cureus | 以哮吼診斷的幼童，說明何時需重新考慮鑑別診斷 |
| [25944348](https://pubmed.ncbi.nlm.nih.gov/25944348/) | 2015 | 回顧性分析 | Otolaryngol Head Neck Surg | 喉切除術圍手術期抗生素選擇與併發症的關聯 |
| [38145982](https://pubmed.ncbi.nlm.nih.gov/38145982/) | 2024 | 回顧性分析 | Eur Arch Otorhinolaryngol | 糖尿病患者頸部膿瘍的細菌分布與抗生素選擇策略 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-10610 | A P CAP 250MG | 單一成分 | THE UNITED LABORATORIES LTD | 有效 |
| HK-14294 | NEO BRITIN CAP 500MG | 單一成分 | VICKMANS LABORATORIES LTD | 有效 |
| HK-25559 | BEST 500 CAP 500MG | 單一成分 | CEUTICAL TRADING COMPANY LIMITED | 有效 |
| HK-25561 | BEST 250 CAP 250MG | 單一成分 | CEUTICAL TRADING COMPANY LIMITED | 有效 |
| HK-26669 | NEO BRITIN-Y CAP 250MG | 單一成分 | VICKMANS LABORATORIES LTD | 有效 |

上表列出其中 5 張（共 32 張）。

<!-- licenses:end -->

Ampicillin Trihydrate 在香港的市場狀態為「已上市」，有多張有效許可證。本地記錄中這些許可證沒有核准適應症文字。

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 模型分數高（0.9997），但沒有針對喉炎的臨床試驗，也沒有直接研究，證據等級僅為 L5。
- 相關文獻多為會厭炎等病況的描述性研究，並提示 ampicillin 抗藥性是顯著限制。

**若要推進需要：**
- 取得 ampicillin 的作用機轉資料，並釐清其與喉炎常見病原的關聯。
- 搜尋並評估直接針對細菌性喉炎的臨床研究，區分細菌性與病毒性喉炎。
- 取得本地仿單的警語、禁忌與交互作用資料，完成安全性篩選。
- 評估本地病原菌對 ampicillin 的抗藥情形。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: ampicillin prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4134cd79-c895-4e6e-b1d5-8e01c38bf2d1) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: ampicillin prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4134cd79-c895-4e6e-b1d5-8e01c38bf2d1) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

