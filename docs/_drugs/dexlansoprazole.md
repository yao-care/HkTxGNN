---
layout: default
title: Dexlansoprazole
parent: 僅模型預測 (L5)
nav_order: 267
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "DEXLANSOPRAZOLE"
predicted_indications: ["gastroduodenitis", "duodenal obstruction", "achlorhydria", "leather-bottle stomach"]
description: "Dexlansoprazole：預測新適應症為Gastroduodenitis（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Dexlansoprazole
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

## Dexlansoprazole: Gastroduodenitis
{: .text-alpha }

## 一句話總結

Dexlansoprazole 是質子幫浦抑制劑（PPI），原本用於消化性潰瘍、胃食道逆流症（GERD）及食道炎。
目前有 **2 個相關的 Phase 3 臨床試驗**和 **3 篇文獻**支持這個方向。
需注意：此預測與原適應症高度重疊，並非真正的新適應症。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Gastroduodenitis |
| TxGNN 預測分數 | 0.9998 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Proceed with Guardrails |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Dexlansoprazole 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Dexlansoprazole屬於一類抗分泌化合物，即取代苯并咪唑類，其藉由特異性抑制胃壁細胞分泌表面的(H +, K + )-ATPase而抑制胃酸分泌。由於此酵素被視為壁細胞內的酸（質子）幫浦，dexlansoprazole因可阻斷胃酸生成的最後步驟而被歸類為胃質子幫浦抑制劑。」英文原文："Dexlansoprazole belongs to a class of antisecretory compounds, the substituted benzimidazoles, that suppress gastric acid secretion by specific inhibition of the (H +, K + )-ATPase at the secretory surface of the gastric parietal cell. Because this enzyme is regarded as the acid (proton) pump within the parietal cell, dexlansoprazole has been characterized as a gastric proton-pump inhibitor, in that it blocks the final step of acid production."（[DailyMed: Dexlansoprazole Delayed Release (dexlansoprazole) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=55c550b4-eb8b-4e69-9c09-fa5125a52e65)，版本日期 2026-11-04；查閱日期 2026-11-19）。根據已知資訊，Dexlansoprazole 是 PPI 類藥物，
透過不可逆地抑制胃壁細胞的 H+/K+-ATPase（質子幫浦）來減少胃酸分泌。

消化性潰瘍屬酸相關疾病，降低胃酸可讓潰瘍癒合。

不過，目前登記的 Phase 3 試驗主要是**糜爛性食道炎**的癒合與維持研究，並非潰瘍癒合的直接終點，屬於透過共同的抑酸機轉提供的間接支持。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00251719](https://clinicaltrials.gov/study/NCT00251719) | Phase 3 | 完成 | 2054 | Dexlansoprazole MR 60/90 mg 對比 Lansoprazole 30 mg，治療糜爛性食道炎 8 週的癒合效果 |
| [NCT00251693](https://clinicaltrials.gov/study/NCT00251693) | Phase 3 | 完成 | 2038 | 同上設計的姊妹試驗，評估糜爛性食道炎癒合 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [38345252](https://pubmed.ncbi.nlm.nih.gov/38345252/) | 2024 | 系統性回顧／網絡統合分析 | Am J Gastroenterol | 比較 P-CAB 與 PPI 治療 LA 分級 C/D 食道炎的療效與安全性 |
| [18821474](https://pubmed.ncbi.nlm.nih.gov/18821474/) | 2008 | Review | Curr Opin Investig Drugs | 介紹 Dexlansoprazole 緩釋劑型用於逆流性食道炎的開發 |
| [36150104](https://pubmed.ncbi.nlm.nih.gov/36150104/) | 2022 | 前臨床／機轉研究 | J Chin Med Assoc | 探討 PPI 抑制液泡型 ATPase 與內質網壓力，及其與胃癌風險的可能關聯 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-61373 | DEXILANT DELAYED RELEASE CAPSULES 30MG | 單一成分 | TAKEDA PHARMACEUTICALS (HONG KONG) LIMITED | 有效 |
| HK-61372 | DEXILANT DELAYED RELEASE CAPSULES 60MG | 單一成分 | TAKEDA PHARMACEUTICALS (HONG KONG) LIMITED | 有效 |

<!-- licenses:end -->

## 安全性考量

- **知識圖譜標示的疾病關聯禁忌**（非仿單內容，僅供參考）：肝病、膽囊疾病、骨質疏鬆、停經後骨質疏鬆、骨折。
- **藥物交互作用**：共查詢到 100 筆，以下為部分重點：
  - 嚴重（Major）：Acalabrutinib、Atazanavir
  - 中度（Moderate）：Fosamprenavir、Foscarnet、Fostamatinib、Furosemide、Gefitinib、Hydrochlorothiazide、Bosutinib、Bumetanide 等
  - 輕微（Minor）：Acetylsalicylic acid、Axitinib、Brivaracetam、Cyanocobalamin

主要警語與正式禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 有 2 個已完成的大型 Phase 3 RCT（超過 2000 人）支持其抑酸療效與安全性，且已在香港上市。但試驗終點為糜爛性食道炎，並非潰瘍癒合，且此適應症屬於原有用途範圍，不是真正的藥物再利用。

**若要推進需要：**
- 確認香港許可證核准的適應症文字，釐清是否已涵蓋消化性潰瘍
- 取得潰瘍癒合為主要終點的直接臨床證據（可關注進行中的 Phase 4 試驗 NCT07344506 之結果）
- 取得詳細的作用機轉資料及仿單的警語與禁忌症
- 針對肝病、骨質疏鬆／骨折風險族群及 Acalabrutinib、Atazanavir 等重大交互作用，制定用藥監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Dexlansoprazole Delayed Release (dexlansoprazole) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=55c550b4-eb8b-4e69-9c09-fa5125a52e65) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

