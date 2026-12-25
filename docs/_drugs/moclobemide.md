---
layout: default
title: Moclobemide
parent: 中證據等級 (L3-L4)
nav_order: 595
evidence_level: L3
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "MOCLOBEMIDE"
predicted_indications: ["agoraphobia", "benign paroxysmal torticollis of infancy"]
description: "Moclobemide：預測新適應症為懼曠症 (agoraphobia)（證據等級 L3）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Moclobemide
{: .fs-9 }

證據等級: **L3** | 預測適應症: **2** 個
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

## Moclobemide: 懼曠症 (agoraphobia)
{: .text-alpha }

## 一句話總結

Moclobemide 是一種可逆性單胺氧化酶 A 抑制劑（RIMA），原本用於焦慮症、精神官能症與輕鬱症（dysthymic disorder）。
TxGNN 模型預測它可能對**懼曠症 (Agoraphobia)** 有效，
目前**無登記的臨床試驗**，但有 **10 篇文獻**支持這個方向，其中包含 2 篇 RCT。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 懼曠症 (agoraphobia) |
| TxGNN 預測分數 | 0.9943 |
| 證據等級 | L3（有 RCT 與回顧文獻，但無已完成的 Phase 3 試驗登記，故保守判定） |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold（待補充安全性與機轉資料後，可轉為 Proceed with Guardrails） |

---

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Moclobemide 作用機轉（非官方翻譯）：「單胺氧化酶A抑制劑」。英文原文："Monoamine oxidase A inhibitor"（[ChEMBL CHEMBL86304 (moclobemide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL86304)，CC BY-SA 3.0；查閱日期 2026-11-19）。根據藥理學一般知識，Moclobemide 是可逆性的 MAO-A 抑制劑，能提高突觸間的血清素、正腎上腺素與多巴胺濃度。這條單胺類路徑，也正是治療恐慌症（含或不含懼曠症）的抗憂鬱藥所作用的路徑。

原適應症（焦慮症、精神官能症、輕鬱症）與懼曠症在病理生理上有重疊。懼曠症臨床上多與恐慌症並存，而文獻顯示 Moclobemide 已被實際用於恐慌症和社交焦慮症的研究。因此 TxGNN 的高分預測在機轉與臨床上都有一定合理性。需要注意，此機轉推論來自一般藥理知識，而非本報告所整理的資料。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [10448444](https://pubmed.ncbi.nlm.nih.gov/10448444/) | 1999 | RCT | Br J Psychiatry | 隨機安慰劑對照試驗，比較 Moclobemide、認知行為治療及兩者合併用於伴有懼曠症的恐慌症 |
| [10361962](https://pubmed.ncbi.nlm.nih.gov/10361962/) | 1999 | RCT | Eur Arch Psychiatry Clin Neurosci | 雙盲隨機試驗，比較 Moclobemide 450 mg/日與 Clomipramine 150 mg/日治療恐慌症（含或不含懼曠症），共 135 名患者 |
| [8313401](https://pubmed.ncbi.nlm.nih.gov/8313401/) | 1993 | 臨床試驗／回顧 | Clin Neuropharmacol | 探討可逆性 MAO-A 抑制劑（含 Moclobemide）在恐慌症的療效，指出其較不需飲食限制、交互作用較少、耐受性較佳 |
| [28867934](https://pubmed.ncbi.nlm.nih.gov/28867934/) | 2017 | Review | Dialogues Clin Neurosci | 焦慮症（含恐慌症／懼曠症）治療建議，依據指引與統合分析 |
| [32002937](https://pubmed.ncbi.nlm.nih.gov/32002937/) | 2020 | Review | Adv Exp Med Biol | 焦慮症藥物治療建議，涵蓋恐慌症／懼曠症 |
| [7717094](https://pubmed.ncbi.nlm.nih.gov/7717094/) | 1995 | Review | Acta Psychiatr Scand Suppl | RIMA 類藥物回顧，Moclobemide 在 4 項安慰劑對照雙盲試驗中顯示明確抗憂鬱作用 |
| [16850261](https://pubmed.ncbi.nlm.nih.gov/16850261/) | 2006 | 神經影像比較研究 | Metab Brain Dis | 比較 Citalopram 與 Moclobemide 對社交焦慮症靜息腦灌注的影響 |
| [12006898](https://pubmed.ncbi.nlm.nih.gov/12006898/) | 2002 | 概念模型／再分析 | J Clin Psychopharmacol | 以 Moclobemide 為例分析恐慌症治療反應模型 |
| [7954487](https://pubmed.ncbi.nlm.nih.gov/7954487/) | 1994 | 開放標示前導研究 | Clin Neuropharmacol | 35 名社交畏懼症患者服用 Moclobemide 12 週，恐懼與迴避症狀皆改善，耐受性良好 |
| [7892341](https://pubmed.ncbi.nlm.nih.gov/7892341/) | 1995 | 個案報告 | Psychiatr Prax | 難治型恐慌症（含懼曠症）患者，經 Imipramine、Moclobemide 併用行為治療後緩解 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-35868 | AURORIX TAB 150MG | 單一成分 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-moclobemide-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Moclobemide 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | moclobemide | 1 |
| 註冊證持有商 | VIATRIS HEALTHCARE HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-moclobemide-1 -->

## 安全性考量

- **藥物作用標的**：Moclobemide 作用於單胺氧化酶 A (MAO-A) 與單胺氧化酶 B (MAO-B)，其中 MAO-A 為主要作用標的。併用其他影響單胺代謝或血清素的藥物時，需特別留意。

其餘警語與禁忌症資料不足，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 懼曠症有 2 篇 RCT（皆針對伴有或不含懼曠症的恐慌症）及數篇回顧支持，證據方向正面，但沒有登記的臨床試驗，也沒有針對懼曠症本身的已完成 Phase 3 試驗。
- 目前缺少仿單的警語與禁忌症資料，且作用機轉資料不完整，無法完成安全性篩選，因此暫不建議直接推進。

**若要推進需要：**
- 取得香港衛生署的仿單，確認警語、禁忌症與核准適應症
- 補齊 DrugBank 的作用機轉資料
- 詳細審閱 2 篇 RCT 的懼曠症分層結果
- 評估與血清素類藥物及擬交感神經藥物的交互作用風險，並訂定監測計畫

---

### 附註：其他預測適應症

TxGNN 排名第 2 的預測為**嬰兒良性陣發性斜頸**（分數 0.9930），目前無臨床試驗與文獻支持，證據等級為 L5，建議決策為 Hold。該疾病為自限性的兒科陣發性疾患，與 MAO-A 抑制的關聯不明，且對嬰兒使用抗憂鬱類 MAO 抑制劑有安全疑慮，不建議優先投入。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL86304 (moclobemide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL86304) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

