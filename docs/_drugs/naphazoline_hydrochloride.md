---
layout: default
title: Naphazoline Hydrochloride
parent: 僅模型預測 (L5)
nav_order: 717
evidence_level: L5
indication_count: 10
drugbank_id: DB06711
monitor_inn: "Naphazoline"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "alopecia", "primary hereditary glaucoma", "hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "open-angle glaucoma", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature"]
last_modified_at: 2026-12-22
description: "Naphazoline Hydrochloride：預測新適應症為頭皮單純性毛髮稀少症 (hypotrichosis simplex of the scalp)（證據等級 L5）。香港藥劑製品註冊：37 張（有效 36 張）"
---

# Naphazoline Hydrochloride
{: .fs-9 }

證據等級: **L5** | 預測適應症: **10** 個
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

## Naphazoline Hydrochloride: 頭皮單純性毛髮稀少症 (hypotrichosis simplex of the scalp)
{: .text-alpha }

## 一句話總結

Naphazoline Hydrochloride 是一種 α-腎上腺素受體促效劑（血管收縮劑），在香港以眼藥水與鼻用製劑為主。
TxGNN 模型預測它可能對**頭皮單純性毛髮稀少症 (hypotrichosis simplex of the scalp)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 頭皮單純性毛髮稀少症 (hypotrichosis simplex of the scalp) |
| TxGNN 預測分數 | 0.9983 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 36 張／共 37 張） |
| 許可證數 | 37 張（有效 36 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Naphazoline Hydrochloride 作用機轉（非官方翻譯）：「α 腎上腺素受體促效劑」。英文原文："Adrenergic receptor alpha agonist"（[ChEMBL CHEMBL1706 (naphazoline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1706)，CC BY-SA 3.0；查閱日期 2026-12-22）。已知 naphazoline 屬於 α-腎上腺素受體促效劑，作用是使局部血管收縮，常用於眼部與鼻部的充血緩解。

從機轉上看，目前**找不到**合理的路徑能說明血管收縮劑可促進毛髮生長。遺傳性毛髮稀少症主要由毛囊發育相關的基因缺陷所致，而血管收縮理論上反而可能降低頭皮血流灌注。

因此，這個高分預測較可能反映模型中毛髮疾病相關項目彼此接近的網路特性，而非藥物本身的生物學依據。在沒有實證前，應將它視為純假說。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

香港共有多張含 naphazoline 的許可證，其中單一成分製劑 8 張仍有效，主要為眼藥水與鼻用滴劑／噴劑。下表僅列出單一成分的主要許可證（本資料未記載劑型與核准適應症文字）：

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-01641 | NAPHAZOLINE EYE/NOSE DROPS 0.05% | 單一成分 | JEAN-MARIE PHARMACAL CO LTD | 有效 |
| HK-42149 | DROPNALIN EYE DROPS 0.1% | 單一成分 | SHERATON WORLDWIDE DRUGS CO LTD | 有效 |
| HK-43854 | COLDAN NOSE DROPS 0.1% | 單一成分 | FORTUNE NATIONAL (HONG KONG) LIMITED | 有效 |
| HK-43878 | COLDAN EYE DROPS 0.1% | 單一成分 | FORTUNE NATIONAL (HONG KONG) LIMITED | 有效 |
| HK-54157 | RINO-NAFTAZOLINA NASAL SPRAY 0.2% | 單一成分 | SHERATON WORLDWIDE DRUGS CO LTD | 有效 |

上表列出其中 5 張（共 37 張）。

<!-- licenses:end -->

## 安全性考量

- **藥物交互作用**：本次資料查詢未找到相關紀錄。
- 其他原廠仿單的警語與禁忌資訊尚未取得，請參考原廠仿單。
- 需特別留意：從藥理上看，擬交感神經藥物可能引起散瞳，窄角型青光眼患者使用 naphazoline 製劑通常需要謹慎。這點與本預測清單中的青光眼相關項目有關，若日後考慮推進，需先釐清此安全疑慮。

## 結論與下一步

**決策：Hold**

**理由：**
- 這個預測僅來自模型分數，沒有任何臨床試驗或文獻，且機轉上缺乏合理性（血管收縮反而可能不利毛髮生長），證據等級為 L5。

**若要推進需要：**
- 取得 DrugBank 的完整作用機轉資料，並檢視是否存在任何與毛囊相關的生物學路徑
- 進行文獻與臨床試驗的系統性檢索，確認是否有直接研究此疾病的證據
- 取得香港衞生署的仿單，完成警語與禁忌的安全性審查
- 若有前臨床資料支持，再評估外用給藥途徑與劑型的適用性

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1706 (naphazoline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1706) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1706 (naphazoline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1706) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

