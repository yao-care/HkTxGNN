---
layout: default
title: Bosentan
parent: 僅模型預測 (L5)
nav_order: 126
evidence_level: L5
indication_count: 8
monitor_inn: "BOSENTAN"
predicted_indications: ["rheumatoid arthritis", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "pseudoxanthoma elasticum, forme fruste", "kyphoscoliotic heart disease", "elastoma", "gout", "hypertrichosis (disease)"]
last_modified_at: 2026-11-24
description: "Bosentan：預測新適應症為類風濕性關節炎 (rheumatoid arthritis)（證據等級 L5）。香港藥劑製品註冊：10 張（有效 10 張）"
---

# Bosentan
{: .fs-9 }

證據等級: **L5** | 預測適應症: **8** 個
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

## Bosentan：內皮素受體拮抗劑 → 類風濕性關節炎 (rheumatoid arthritis)
{: .text-alpha }

## 一句話總結

Bosentan 是一種雙重內皮素受體（ETA/ETB）拮抗劑。
TxGNN 模型預測它可能對**類風濕性關節炎 (rheumatoid arthritis)** 有效，
但目前**沒有臨床試驗**，僅有少數動物模型的前臨床研究，尚無直接以人體類風濕性關節炎為對象的研究。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 類風濕性關節炎 (rheumatoid arthritis) |
| TxGNN 預測分數 | 0.9980 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 10 張／共 10 張） |
| 許可證數 | 10 張（有效 10 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Bosentan 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Bosentan 是內皮素受體 ET A 型及 ET B 型的專一性競爭性拮抗劑。Bosentan 對 ET A 受體的親和力略高於對 ET B 受體的親和力。雙重內皮素阻斷的臨床影響尚不清楚。」英文原文："Bosentan is a specific and competitive antagonist at endothelin receptor types ET A and ET B. Bosentan has a slightly higher affinity for ET A receptors than for ET B receptors. The clinical impact of dual endothelin blockage is unknown."（[DailyMed: Tracleer (bosentan) prescribing information, Actelion Pharmaceuticals US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=749e42fb-2fe0-45dd-9268-b43bb3f4081c)，版本日期 2025-11-17；查閱日期 2026-11-19）。根據已知資訊，Bosentan 屬於內皮素受體拮抗劑，可同時阻斷 ETA 與 ETB 受體。

內皮素-1 與滑膜發炎、血管功能異常及細胞激素釋放（TNF-α、IL-17、LTB4）有關。小鼠研究顯示，bosentan 可透過 TNF 相關機制改善膠原蛋白誘發的關節炎，且內皮素也參與調節 zymosan 誘發的關節炎。這提供了機轉上的合理推測。

但需要注意：這些資料全為動物模型，目前沒有人體類風濕性關節炎的試驗。文獻中與人體相關的內容，主要是結締組織疾病合併肺動脈高壓的治療，並非針對類風濕性關節炎本身的療效。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

下列文獻均未在人體中直接研究 bosentan 治療類風濕性關節炎。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [22249931](https://pubmed.ncbi.nlm.nih.gov/22249931/) | 2012 | 前臨床（動物模型） | Inflammation Research | Bosentan 可改善小鼠膠原蛋白誘發的關節炎，與 TNF-α 誘導內皮素系統基因有關 |
| [18515326](https://pubmed.ncbi.nlm.nih.gov/18515326/) | 2008 | 前臨床（動物模型） | Journal of Leukocyte Biology | 內皮素調節 zymosan 誘發關節炎的發炎反應，涉及 LTB4、TNF-α、CXCL-1 |
| [24268012](https://pubmed.ncbi.nlm.nih.gov/24268012/) | 2014 | Review | Rheumatic Diseases Clinics of North America | 結締組織疾病相關肺動脈高壓的回顧，預後不良且治療選項增加 |
| [16218473](https://pubmed.ncbi.nlm.nih.gov/16218473/) | 2005 | Review | Lupus | 肺動脈高壓為結締組織疾病的併發症，類風濕性關節炎較少見 |
| [19487226](https://pubmed.ncbi.nlm.nih.gov/19487226/) | 2009 | Review | Rheumatology (Oxford) | 血管病變與肺動脈高壓的臨床表現與處置 |
| [18238768](https://pubmed.ncbi.nlm.nih.gov/18238768/) | 2008 | Review | Am J Health-Syst Pharm | 系統性硬化症併發症的藥物治療選項 |
| [20054770](https://pubmed.ncbi.nlm.nih.gov/20054770/) | 2009 | 病例報告 | Kardiologia Polska | Eisenmenger 症候群合併幼年型類風濕性關節炎，以 bosentan 治療前者，屬偶然共病 |
| [19969421](https://pubmed.ncbi.nlm.nih.gov/19969421/) | 2010 | 前臨床（非 bosentan 專屬） | Pain | IL-17 參與小鼠抗原誘發關節炎的疼痛過敏 |
| [16766656](https://pubmed.ncbi.nlm.nih.gov/16766656/) | 2006 | 前臨床（非 bosentan 專屬） | PNAS | IL-15 誘發的疼痛過敏涉及內皮素，可被雙重內皮素受體拮抗劑抑制 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-65123 | PMS-BOSENTAN TABLETS 62.5MG | 單一成分 | DCH AURIGA (HONG KONG) LIMITED - HEALTHCARE DIVISION | 有效 |
| HK-65124 | PMS-BOSENTAN TABLETS 125MG | 單一成分 | DCH AURIGA (HONG KONG) LIMITED - HEALTHCARE DIVISION | 有效 |
| HK-65646 | PULMONAT TABLETS 125MG | 單一成分 | I & C (HONG KONG) LIMITED | 有效 |
| HK-65648 | PULMONAT TABLETS 62.5MG | 單一成分 | I & C (HONG KONG) LIMITED | 有效 |
| HK-65769 | ACCORD BOSENTAN TABLETS 62.5MG | 單一成分 | JACOBSON MARKETING LIMITED | 有效 |

上表列出其中 5 張（共 10 張）。

<!-- licenses:end -->

香港含本藥成分的許可證皆為 bosentan 單方製劑，張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表。許可證明細由系統另行提供，本地資料中未記載核准適應症文字。

<!-- review:begin hk-lic-20261201s-bosentan-1 -->

> **查核更正（2026-12-01）**：原文為「香港共有 bosentan 單方製劑許可證，目前皆為有效，上市狀態為已上市。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-bosentan-1 -->

<!-- review:begin hk-lf-20261225-bosentan-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Bosentan 在資料中有 10 項註冊，其中 10 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | bosentan | 10 |
| 註冊證持有商 | JACOBSON MARKETING LIMITED | 3 |
| 註冊證持有商 | I & C (HONG KONG) LIMITED | 2 |
| 註冊證持有商 | DCH AURIGA (HONG KONG) LIMITED - HEALTHCARE DIVISION | 2 |
| 註冊證持有商 | SINO PACIFIC PHARMA COMPANY LIMITED | 1 |
| 註冊證持有商 | TRENTON-BOMA LTD | 1 |
| 註冊證持有商 | 其餘 1 項 | 1 |
| 製劑類別 | 單一成分 | 10 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 10 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-bosentan-1 -->

## 安全性考量

- **藥物交互作用**：已查詢到多項交互作用（共 100 筆），其中列出者多為中度，例如：Hydrocortisone、Dexamethasone、Betamethasone、Triamcinolone、Pioglitazone、Aprepitant、Metronidazole、Clarithromycin、Cimetidine、Cisapride 及數種降血糖藥（如 Canagliflozin、Dapagliflozin、Empagliflozin）。

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗，也沒有直接以人體類風濕性關節炎為對象的研究；現有支持僅限於小鼠模型，故證據等級為 L5。
- 高 TxGNN 分數僅代表模型預測，不代表療效。

**若要推進需要：**
- 取得 bosentan 詳細的作用機轉資料
- 在人體類風濕性關節炎族群的探索性臨床研究（如 Phase 2）
- 取得香港原廠仿單的警語與禁忌症，評估肝毒性等風險，並衡量在關節炎族群中的利弊
- 更多動物與轉譯研究，確認內皮素通路在類風濕性關節炎的角色

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Tracleer (bosentan) prescribing information, Actelion Pharmaceuticals US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=749e42fb-2fe0-45dd-9268-b43bb3f4081c) |
| 2026-12-01 | 「皆有效、已上市」→ 指向快速總覽與表；單方保留 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 10 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

