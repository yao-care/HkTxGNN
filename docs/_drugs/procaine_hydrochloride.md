---
layout: default
title: Procaine Hydrochloride
parent: 僅模型預測 (L5)
nav_order: 872
evidence_level: L5
indication_count: 10
drugbank_id: DB00721
monitor_inn: "Procaine"
predicted_indications: ["methemoglobinemia", "methemoglobinemia, alpha type", "Tourette syndrome", "anaphylaxis", "methemoglobin reductase deficiency", "hyperthyroidism", "fibromyalgia", "tendinitis", "myositis fibrosa", "idiopathic granulomatous myositis"]
last_modified_at: 2026-12-22
description: "Procaine Hydrochloride：預測新適應症為甲基血紅素血症 (methemoglobinemia)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Procaine Hydrochloride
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

## Procaine Hydrochloride: 甲基血紅素血症 (methemoglobinemia)
{: .text-alpha }

## 一句話總結

Procaine Hydrochloride 是一種酯類局部麻醉劑，目前香港僅有含此成分的複方製劑許可證。
TxGNN 模型預測它可能對**甲基血紅素血症 (methemoglobinemia)** 有效，但現有 5 篇相關文獻多半指出 procaine 是**引發**該病的原因，而非治療藥物，且沒有任何臨床試驗。這個預測帶有明顯的安全疑慮。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 甲基血紅素血症 (methemoglobinemia) |
| TxGNN 預測分數 | 0.9950 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Procaine Hydrochloride 作用機轉（非官方翻譯）：「鈉離子通道 α 次單元阻斷劑」。英文原文："Sodium channel alpha subunit blocker"（[ChEMBL CHEMBL1200841 (procaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200841)，CC BY-SA 3.0；查閱日期 2026-12-22）。Procaine 屬於鈉通道阻斷型的酯類局部麻醉劑，但這無法直接解釋它對甲基血紅素血症有何治療作用。

相反地，現有文獻顯示 procaine 與同類局部麻醉劑（如 lignocaine）是甲基血紅素血症的**誘發因子**。Procaine 會代謝為對胺基苯甲酸（PABA）及類苯胺代謝物，這些物質可能氧化血紅素。因此 TxGNN 的高分最可能反映的是藥物與疾病在網絡上的鄰近關係，而非治療效益。

換言之，這是一個不良反應關聯，現有證據並不支持把它當作治療藥物。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [3691245](https://pubmed.ncbi.nlm.nih.gov/3691245/) | 1987 | 臨床研究 | Zhonghua Wai Ke Za Zhi | 探討靜脈注射 procaine 麻醉對甲基血紅素濃度的影響（無摘要，方向未能確認） |
| [5529388](https://pubmed.ncbi.nlm.nih.gov/5529388/) | 1970 | 病例報告 | Acta Physiol Latino Am | 靜脈注射 procaine 引起甲基血紅素血症 |
| [14246695](https://pubmed.ncbi.nlm.nih.gov/14246695/) | 1965 | 病例報告 | Lancet | 使用 lignocaine 後發生甲基血紅素血症 |
| [6705717](https://pubmed.ncbi.nlm.nih.gov/6705717/) | 1984 | 回顧 | Drugs | 局部麻醉劑的合理使用，為一般性回顧 |
| [5644303](https://pubmed.ncbi.nlm.nih.gov/5644303/) | 1968 | 藥物動力學研究 | Am J Obstet Gynecol | Procaine 與 PABA 通過人類胎盤的情形 |

這些文獻都未顯示 procaine 可治療甲基血紅素血症，且皆為 1960–1980 年代的舊資料。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66905 | STERILE CONCENTRATE FOR CARDIOPLEGIA INFUSION | 複方 | THE INTERNATIONAL MEDICAL COMPANY LIMITED | 有效 |

<!-- licenses:end -->

香港目前僅有 1 張含 procaine 的複方製劑許可證（心臟停搏液灌注用無菌濃縮液，許可證號 HK-66905），屬複方產品，其資料不能代表單一成分 procaine 的核准或上市情形。

## 安全性考量

- **甲基血紅素血症風險**：文獻顯示 procaine 及同類局部麻醉劑可能誘發甲基血紅素血症，這與預測的「治療」方向相反。
- **過敏反應**：酯類局部麻醉劑可經 PABA 代謝物引起過敏反應。
- **高風險族群**：甲基血紅素還原酶活性低下的患者，對氧化性藥物特別敏感。

其餘安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
現有文獻顯示 procaine 是甲基血紅素血症的誘發因子，沒有任何研究直接證明它能治療此病，因此證據等級為 L5。TxGNN 的高分更像是網絡關聯的假象，並帶有安全疑慮，不建議推進。

**若要推進需要：**
- 釐清預測方向：確認這是否只是不良反應關聯，如是則終止此方向。
- 取得完整的作用機轉資料與香港仿單的警語及禁忌資訊。
- 若仍要探索，需先有機轉與安全性的前臨床證據，再考慮任何臨床試驗設計。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1200841 (procaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200841) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1200841 (procaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200841) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

