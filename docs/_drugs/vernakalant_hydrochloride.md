---
layout: default
title: Vernakalant Hydrochloride
parent: 僅模型預測 (L5)
nav_order: 1103
evidence_level: L5
indication_count: 5
drugbank_id: DB06217
monitor_inn: "Vernakalant"
predicted_indications: ["stroke disorder", "sick sinus syndrome 2, autosomal dominant", "sarcoglycanopathy", "Wildervanck syndrome", "ABri amyloidosis"]
last_modified_at: 2026-12-22
description: "Vernakalant Hydrochloride：預測新適應症為中風疾病 (stroke disorder)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Vernakalant Hydrochloride
{: .fs-9 }

證據等級: **L5** | 預測適應症: **5** 個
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

## Vernakalant Hydrochloride: 中風疾病 (stroke disorder)
{: .text-alpha }

## 一句話總結

Vernakalant 是一種心房選擇性的抗心律不整藥物，臨床上用於近期發作心房顫動的快速轉復。
TxGNN 模型預測它可能對**中風疾病 (stroke disorder)** 有效，但目前**沒有臨床試驗**，文獻共 17 篇，皆為心房顫動治療的一般性回顧或觀察研究，**沒有任何研究直接檢驗 vernakalant 對中風的效果**。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 中風疾病 (stroke disorder) |
| TxGNN 預測分數 | 0.9983 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Vernakalant Hydrochloride 作用機轉（非官方翻譯）：「Kir3.1/Kir3.4 阻斷劑；電壓門控鉀離子通道 Kv1.5 次單元阻斷劑；HERG 阻斷劑；電壓門控鉀離子通道 Kv4.3 次單元阻斷劑」。英文原文："Kir3.1/Kir3.4 blocker; Voltage-gated potassium channel subunit Kv1.5 blocker; HERG blocker; Voltage-gated potassium channel subunit Kv4.3 blocker"（[ChEMBL CHEMBL2107383 (vernakalant hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107383)，CC BY-SA 3.0；查閱日期 2026-12-22）。就已知的藥理特性而言，vernakalant 屬於心房選擇性離子通道阻斷劑，作用於心房較為集中的鉀電流與頻率依賴性鈉通道，用於將近期發作的心房顫動轉為竇性心律。

心房顫動是心因性栓塞性中風的重要成因，因此從邏輯上，恢復竇性心律「理論上」可能降低中風風險。但這個關聯是間接的：轉復過程本身就帶有血栓栓塞風險，而且沒有證據顯示 vernakalant 能預防或治療中風。Vernakalant 也沒有已知的神經保護機轉。

因此，這個極高的預測分數較可能反映「心房顫動與中風」之間的疾病關聯，而非藥物對中風的直接療效。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

下列文獻皆以心房顫動為主題，並未直接研究 vernakalant 對中風的作用，僅能作為背景參考。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [38828867](https://pubmed.ncbi.nlm.nih.gov/38828867/) | 2024 | 系統性回顧／網絡統合分析 | Cochrane Database Syst Rev | 比較電轉復與藥物轉復用於心房顫動、撲動及心房頻脈 |
| [22166900](https://pubmed.ncbi.nlm.nih.gov/22166900/) | 2012 | Review | Lancet | 心房顫動管理進展，強調中風風險分層與口服抗凝血劑 |
| [17371199](https://pubmed.ncbi.nlm.nih.gov/17371199/) | 2007 | Review | Expert Opin Investig Drugs | 彙整 vernakalant 的機轉特性與用於心房顫動轉復的開發經驗 |
| [19678722](https://pubmed.ncbi.nlm.nih.gov/19678722/) | 2009 | Review | J Manag Care Pharm | 心房顫動的藥物治療，現有與新興選項 |
| [21323608](https://pubmed.ncbi.nlm.nih.gov/21323608/) | 2011 | Review | Expert Opin Pharmacother | 抗心律不整藥物於心房顫動轉復與節律控制的角色 |
| [23553811](https://pubmed.ncbi.nlm.nih.gov/23553811/) | 2013 | Review | Pharmacotherapy | 心房顫動管理的臨床更新 |
| [22576674](https://pubmed.ncbi.nlm.nih.gov/22576674/) | 2012 | Review | Curr Hypertens Rep | 高血壓患者心房顫動的近期試驗，提及 vernakalant 與 dronedarone |
| [24886207](https://pubmed.ncbi.nlm.nih.gov/24886207/) | 2014 | 觀察性研究 | J Cardiothorac Surg | 心臟手術後新發心房顫動，採用 vernakalant、flecainide 與電轉復的階梯式策略 |
| [27292602](https://pubmed.ncbi.nlm.nih.gov/27292602/) | 2016 | 觀察性研究 | Am J Emerg Med | 急診近期發作心房顫動藥物轉復的安全性與療效，追蹤 30 天血栓栓塞 |
| [24526513](https://pubmed.ncbi.nlm.nih.gov/24526513/) | 2014 | 登錄研究 | Cardiol J | 波蘭心房顫動轉復的治療模式與成功率 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-61191 | BRINAVESS CONCENTRATE FOR SOLUTION FOR INFUSION 20MG/ML | 單一成分 | EDDINGPHARM (HONG KONG) COMPANY LIMITED | 有效 |

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗或文獻直接研究 vernakalant 對中風的效果，證據等級僅為 L5。高分主要反映心房顫動與中風的疾病關聯，而非藥物的直接療效。
- 轉復本身帶有血栓栓塞風險，若貿然視為中風相關用途，可能造成誤導。

**若要推進需要：**
- 取得詳細的作用機轉資料，釐清是否存在中風相關的直接機轉
- 取得香港仿單的警語與禁忌症，完成安全性篩選
- 設計能直接評估中風結局（如心房顫動轉復後的栓塞事件）的研究，再重新評估證據等級

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL2107383 (vernakalant hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107383) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL2107383 (vernakalant hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107383) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

