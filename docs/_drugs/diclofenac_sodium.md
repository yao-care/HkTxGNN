---
layout: default
title: Diclofenac Sodium
parent: 僅模型預測 (L5)
nav_order: 324
evidence_level: L5
indication_count: 10
drugbank_id: DB00586
monitor_inn: "Diclofenac"
predicted_indications: ["hypotrichosis simplex of the scalp", "acromesomelic dysplasia, Hunter-Thompson type", "pseudoachondroplasia", "brachyolmia", "brachyolmia-amelogenesis imperfecta syndrome", "congenital hypotrichosis milia", "myosclerosis", "diffuse alopecia areata", "juvenile idiopathic arthritis", "WHIM syndrome"]
last_modified_at: 2026-12-22
description: "Diclofenac Sodium：預測新適應症為頭皮單純性毛髮稀少症 (hypotrichosis simplex of the scalp)（證據等級 L5）。香港藥劑製品註冊：204 張（有效 190 張）"
---

# Diclofenac Sodium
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

## Diclofenac Sodium: 頭皮單純性毛髮稀少症 (hypotrichosis simplex of the scalp)
{: .text-alpha }

## 一句話總結

Diclofenac Sodium 是一種非類固醇消炎止痛藥，在香港有大量有效的上市許可證。
TxGNN 模型預測它可能與**頭皮單純性毛髮稀少症 (hypotrichosis simplex of the scalp)** 有關，預測分數為 0.9969。
目前針對這個疾病**沒有任何臨床試驗或文獻**支持，這只是模型的預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 頭皮單純性毛髮稀少症 (hypotrichosis simplex of the scalp) |
| TxGNN 預測分數 | 0.9969 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 190 張／共 204 張） |
| 許可證數 | 204 張（有效 190 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Diclofenac Sodium 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Diclofenac 具有止痛、抗發炎及解熱特性。Diclofenac 的作用機轉與其他 NSAIDs 一樣尚未完全明瞭，但涉及抑制環氧合酶（COX-1 及 COX-2）。」英文原文："Diclofenac has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of diclofenac, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)."（[DailyMed: Diclofenac Sodium Delayed Release (diclofenac sodium) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10991fe6-fafd-49af-9684-83b447c19c67)，版本日期 2026-06-29；查閱日期 2026-12-22）。已知 Diclofenac 是 COX-1 與 COX-2 抑制劑，透過減少前列腺素生成來緩解發炎與疼痛。

頭皮單純性毛髮稀少症是單基因的毛囊疾病，可能與 CDSN、APCDD1、RPL21 等基因變異有關。它的核心問題在毛囊的先天性缺陷，不是前列腺素介導的發炎。COX 抑制無法處理這個根本缺陷，所以**目前找不到合理的機轉連結**。

這個預測應視為待驗證的假說，不能當作有效性的依據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-00170 | VOLTAREN TAB 25 MG ENTERIC COATED | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-18528 | PAINSTOP CAP 25MG | 單一成分 | WILCOME PHARMACEUTICAL CO LTD | 有效 |
| HK-25362 | DICLOFENAC SOD INJ 25MG/ML | 單一成分 | STAR MEDICAL SUPPLIES LTD | 有效 |
| HK-25677 | ALMIRAL TAB ENTERIC-COATED 25MG | 單一成分 | STAR MEDICAL SUPPLIES LTD | 有效 |
| HK-26005 | TAKS TAB ENTERIC-COATED 25MG | 單一成分 | CEUTICAL TRADING COMPANY LIMITED | 有效 |

上表列出其中 5 張（共 204 張）。

<!-- licenses:end -->

Diclofenac Sodium 在香港的市場狀態為已上市，並有多張有效的許可證。許可證明細與核准適應症請以香港衛生署登記資料為準。

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 這個預測只有模型分數，沒有臨床試驗與文獻，證據等級為 L5。
- 疾病的成因是毛囊的遺傳缺陷，而 Diclofenac 的 COX 抑制作用並不針對這類缺陷，機轉上缺乏支持。

**若要推進需要：**
- 取得 Diclofenac 的作用機轉資料，確認是否存在與毛囊發育相關的作用路徑。
- 進行系統性文獻回顧與前臨床研究，找出任何與毛髮生長相關的直接證據。
- 取得原廠仿單的警語、禁忌與藥物交互作用資料，以便後續安全性評估。
- 在出現前臨床或臨床訊號之前，不建議投入進一步的開發資源。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Diclofenac Sodium Delayed Release (diclofenac sodium) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10991fe6-fafd-49af-9684-83b447c19c67) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Diclofenac Sodium Delayed Release (diclofenac sodium) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10991fe6-fafd-49af-9684-83b447c19c67) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

