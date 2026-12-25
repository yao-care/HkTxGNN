---
layout: default
title: Bexarotene
parent: 僅模型預測 (L5)
nav_order: 118
evidence_level: L5
indication_count: 2
monitor_inn: "BEXAROTENE"
predicted_indications: ["primary cutaneous B-cell lymphoma", "lymphosarcoma"]
last_modified_at: 2026-11-24
description: "Bexarotene：預測新適應症為原發性皮膚 B 細胞淋巴瘤 (primary cutaneous B-cell lymphoma)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Bexarotene
{: .fs-9 }

證據等級: **L5** | 預測適應症: **2** 個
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

## Bexarotene: 原發性皮膚 B 細胞淋巴瘤 (primary cutaneous B-cell lymphoma)
{: .text-alpha }

## 一句話總結

Bexarotene 是一種類視色素 X 受體 (RXR) 選擇性促效劑。
TxGNN 模型預測它可能對**原發性皮膚 B 細胞淋巴瘤 (primary cutaneous B-cell lymphoma)** 有效，
但目前**沒有直接研究此疾病的臨床試驗**，僅有 10 篇相關文獻（多為皮膚淋巴瘤的綜述與病例報告），證據相當有限。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 原發性皮膚 B 細胞淋巴瘤 (primary cutaneous B-cell lymphoma) |
| TxGNN 預測分數 | 0.9944 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Bexarotene 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Bexarotene 選擇性結合並活化類視色素 X 受體亞型（RXRα、RXRß、RXRγ）。RXRs 可與多種受體夥伴形成異二聚體，例如視黃酸受體（RARs）、維生素 D 受體、甲狀腺受體及過氧化體增殖活化受體（PPARs）。」英文原文："Bexarotene selectively binds and activates retinoid X receptor subtypes (RXRα, RXRß, RXRγ). RXRs can form heterodimers with various receptor partners such as retinoic acid receptors (RARs), vitamin D receptor, thyroid receptor, and peroxisome proliferator activator receptors (PPARs)."（[DailyMed: Targretin (bexarotene) prescribing information, Bausch Health US, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1d056725-0576-4338-8089-6336e768ccdc)，版本日期 2020-04-30；查閱日期 2026-11-19）。就一般藥理知識而言，bexarotene 是 RXR 選擇性促效劑，可活化作為配體依賴性轉錄因子的 RXR，調控基因表現，進而影響細胞生長、分化與凋亡，在惡性 T 細胞株中可誘導凋亡與分化。

預測分數偏高，較可能反映模型在藥物與疾病網絡中，與皮膚 T 細胞淋巴瘤相關節點距離接近，而非 B 細胞特異的機轉證據。RXR 訊號與皮膚 B 細胞淋巴瘤生物學的關聯尚未被證實，已檢索的文獻中也沒有任何一篇評估 bexarotene 用於 B 細胞疾病。

因此，這項預測目前只能視為假說：皮膚淋巴瘤雖同屬一個疾病大類，但 T 細胞與 B 細胞亞型的生物學和治療反應差異很大，不能直接類推。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

下列文獻均為皮膚淋巴瘤的一般性綜述或病例報告，並未直接評估 bexarotene 於原發性皮膚 B 細胞淋巴瘤的療效。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [20806174](https://pubmed.ncbi.nlm.nih.gov/20806174/) | 2010 | 綜述 | Therapeutische Umschau | 概述皮膚淋巴瘤的分類（WHO/EORTC），涵蓋 T 與 B 細胞亞型 |
| [14616487](https://pubmed.ncbi.nlm.nih.gov/14616487/) | 2003 | 綜述 | Australas J Dermatol | 原發性皮膚淋巴瘤的處置，治療選項包括類視色素 |
| [31932947](https://pubmed.ncbi.nlm.nih.gov/31932947/) | 2020 | 綜述 | Der Pathologe | 皮膚淋巴瘤臨床表現與治療，晚期需全身治療（含 bexarotene），主要針對 T 細胞型 |
| [31511903](https://pubmed.ncbi.nlm.nih.gov/31511903/) | 2019 | 綜述 | Der Hautarzt | 內容與上篇相近，屬皮膚淋巴瘤診療綜述 |
| [19786826](https://pubmed.ncbi.nlm.nih.gov/19786826/) | 2009 | 綜述 | Skin Pharmacol Physiol | 皮膚淋巴瘤的新型與實驗性皮膚導向治療 |
| [29881891](https://pubmed.ncbi.nlm.nih.gov/29881891/) | 2018 | 病例系列 | Der Hautarzt | 163 位原發性皮膚淋巴瘤患者的臨床經驗 |
| [15861527](https://pubmed.ncbi.nlm.nih.gov/15861527/) | 2005 | 病例報告 | Croat Med J | EB 病毒相關皮膚 B 細胞淋巴瘤以外用 acyclovir 治療（非 bexarotene） |
| [23941646](https://pubmed.ncbi.nlm.nih.gov/23941646/) | 2013 | 病例報告 | J Cutan Pathol | 皮膚濾泡輔助 T 細胞淋巴瘤的診斷陷阱（T 細胞亞型） |
| [22508770](https://pubmed.ncbi.nlm.nih.gov/22508770/) | 2012 | 病例系列 | Arch Dermatol | 5 例皮膚濾泡輔助 T 細胞淋巴瘤（T 細胞亞型） |
| [15636695](https://pubmed.ncbi.nlm.nih.gov/15636695/) | 2004 | 病例報告 | Clin Lymphoma | 淋巴瘤樣丘疹病合併間變性大細胞淋巴瘤 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68294 | TARGRETIN CAPSULES 75MG | 單一成分 | MAIN LIFE CORP LTD | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-bexarotene-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Bexarotene 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | bexarotene | 1 |
| 註冊證持有商 | MAIN LIFE CORP LTD | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-bexarotene-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（RXR 選擇性促效劑／類視色素） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 文獻顯示可誘發中樞性甲狀腺低下，宜監測甲狀腺功能；另建議監測血脂、肝功能與血球計數 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

## 安全性考量

- **相關疾病風險提示**：已彙整資料顯示，肝衰竭、胰臟炎、肝病、膽囊疾病、甲狀腺低下（含黏液水腫、先天性甲狀腺低下）、糖尿病、糖尿病酮酸中毒、物質濫用／依賴、白血球低下、膽道疾病及阻塞性黃疸等情況需特別留意。此為資料彙整之提示，並非仿單禁忌症文字。
- **藥物交互作用**（共 100 筆，列出部分）：
  - 重大 (Major)：Albiglutide、Alogliptin、Dulaglutide、Eluxadoline、Exenatide
  - 中度 (Moderate)：Hydrocortisone、Triamcinolone、Dexamethasone、Betamethasone、Glimepiride、Glipizide、Glyburide、Cisapride、Granisetron 等
  - 輕微 (Minor)：Aprepitant、Clarithromycin、Clotrimazole

仿單的警語與禁忌症請以原廠仿單為準。

## 結論與下一步

**決策：Hold**

**理由：**
沒有任何臨床試驗或文獻直接研究 bexarotene 於原發性皮膚 B 細胞淋巴瘤，高分數可能只反映與皮膚 T 細胞淋巴瘤的網絡鄰近性；RXR 機轉對 B 細胞疾病的相關性亦未確立，故證據等級為 L5。

**若要推進需要：**
- 補齊 bexarotene 的作用機轉資料，並評估 RXR 訊號在皮膚 B 細胞淋巴瘤中的角色
- 進行前臨床研究（如 B 細胞淋巴瘤細胞株或模型的 bexarotene 反應）
- 取得香港原廠仿單的警語與禁忌症，完成安全性篩檢
- 若前臨床結果正面，再設計針對皮膚 B 細胞淋巴瘤的小型探索性臨床試驗

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Targretin (bexarotene) prescribing information, Bausch Health US, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1d056725-0576-4338-8089-6336e768ccdc) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

