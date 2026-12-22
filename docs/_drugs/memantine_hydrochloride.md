---
layout: default
title: Memantine Hydrochloride
parent: 僅模型預測 (L5)
nav_order: 656
evidence_level: L5
indication_count: 4
drugbank_id: DB01043
monitor_inn: "Memantine"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "kyphoscoliotic heart disease", "migraine with brainstem aura"]
last_modified_at: 2026-12-22
description: "Memantine Hydrochloride：預測新適應症為肺動脈高壓 (pulmonary hypertension)（證據等級 L5）。香港藥劑製品註冊：8 張（有效 8 張）"
---

# Memantine Hydrochloride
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

## Memantine Hydrochloride: 肺動脈高壓 (pulmonary hypertension)
{: .text-alpha }

## 一句話總結

Memantine Hydrochloride 是一種 NMDA 受體拮抗劑類藥物。
TxGNN 模型預測它可能對**肺動脈高壓 (pulmonary hypertension)** 有效，但目前**沒有臨床試驗**，也沒有文獻直接研究 memantine 用於此疾病，證據僅限於模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 肺動脈高壓 (pulmonary hypertension) |
| TxGNN 預測分數 | 0.9954 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 8 張／共 8 張） |
| 許可證數 | 8 張（有效 8 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Memantine Hydrochloride 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「有假說認為，中樞神經系統N-methyl-D-aspartate（NMDA）受體受興奮性胺基酸glutamate持續活化，可能是導致阿茲海默症症狀的原因之一。據推測，memantine透過作為低至中度親和力的非競爭性（開放通道）NMDA受體拮抗劑而發揮治療作用，其優先結合於NMDA受體操控的陽離子通道。」英文原文："Persistent activation of central nervous system N-methyl-D-aspartate (NMDA) receptors by the excitatory amino acid glutamate has been hypothesized to contribute to the symptomatology of Alzheimer’s disease. Memantine is postulated to exert its therapeutic effect through its action as a low to moderate affinity uncompetitive (open-channel) NMDA receptor antagonist which binds preferentially to the NMDA receptor-operated cation channels."（[DailyMed: memantine hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e6977ef-6a0a-4bd9-b500-6ceb15abbd5e)，版本日期 2026-11-20；查閱日期 2026-12-22）。已知 memantine 屬於 NMDA 受體拮抗劑，理論上可調節麩胺酸／NMDA 受體訊號。

有文獻提到麩胺酸／NMDA 受體軸可能與急性肺損傷、肺動脈高壓及糖尿病有關，因此存在假設性的連結。但現有資料並未直接檢驗 memantine 對肺動脈高壓的作用，這個連結目前僅屬推測。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [33500723](https://pubmed.ncbi.nlm.nih.gov/33500723/) | 2021 | 前臨床／機轉研究 | Theranostics | NMDA 受體活化可調節胰島素敏感性與脂質代謝；僅在背景中提及此訊號軸與肺動脈高壓的關聯，未研究 memantine |
| [41739394](https://pubmed.ncbi.nlm.nih.gov/41739394/) | 2026 | 第一期藥動／安全性研究 | Clinical Drug Investigation | MN-08（memantine 的硝酸酯衍生物，開發用於肺動脈高壓）於健康中國受試者的藥動學與耐受性；並未證實為 memantine 本身，也未評估肺動脈高壓療效 |

以上兩篇文獻均未直接研究 memantine 於肺動脈高壓的療效，因此證據等級維持 L5。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-51749 | EBIXA TAB 10MG | 單一成分 | Lundbeck HK Limited | 有效 |
| HK-58231 | EBIXA TAB 20MG | 單一成分 | Lundbeck HK Limited | 有效 |
| HK-61399 | APO-MEMANTINE TAB 10MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-61422 | PMS-MEMANTINE TAB 10MG | 單一成分 | TRENTON-BOMA LTD | 有效 |
| HK-62744 | ALBIX TABLETS 10MG | 單一成分 | LSB (HK) LIMITED | 有效 |

上表列出其中 5 張（共 8 張）。

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
TxGNN 分數雖高，但沒有臨床試驗，也沒有任何文獻直接支持 memantine 用於肺動脈高壓，目前僅屬模型預測（L5）。

**若要推進需要：**
- 取得 memantine 在肺血管 NMDA 受體作用的機轉與前臨床資料（如肺動脈高壓動物模型）
- 釐清 MN-08 與 memantine 的關係及其開發進展，評估是否具參考價值
- 取得香港仿單的警語、禁忌與交互作用資料，進行安全性篩選（特別是心肺族群）
- 如前臨床結果正向，再設計概念驗證的早期臨床試驗

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: memantine hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e6977ef-6a0a-4bd9-b500-6ceb15abbd5e) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: memantine hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e6977ef-6a0a-4bd9-b500-6ceb15abbd5e) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

