---
layout: default
title: Terbutaline
parent: 僅模型預測 (L5)
nav_order: 863
drugbank_id: DB00871
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "Terbutaline"
predicted_indications: ["respiratory malformation", "Rienhoff syndrome"]
description: "Terbutaline：預測新適應症為呼吸道畸形 (respiratory malformation)（證據等級 L5）。香港藥劑製品註冊：19 張（有效 19 張）"
---

# Terbutaline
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

## Terbutaline: 呼吸道畸形 (respiratory malformation)
{: .text-alpha }

## 一句話總結

Terbutaline 是一種 β2 腎上腺素受體促效劑，在香港已有多張單方許可證並於市面流通。
TxGNN 模型預測它可能對**呼吸道畸形 (respiratory malformation)** 有效，但目前僅有 **1 個臨床試驗**（廣泛的兒童藥動學/安全性研究）和一批間接相關的文獻，並無直接針對此疾病的研究，證據相當薄弱。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 呼吸道畸形 (respiratory malformation) |
| TxGNN 預測分數 | 0.9952 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 19 張／共 19 張） |
| 許可證數 | 19 張（有效 19 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Terbutaline 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「體外及體內藥理學研究證實，terbutaline 對 beta 2 -腎上腺素受體具優先作用。雖然已知 beta2-腎上腺素受體是支氣管平滑肌中的主要受體，但數據顯示人類心臟中亦存在一群 beta2-受體，其濃度介於 10% 至 50% 之間。」英文原文："In vitro and in vivo pharmacologic studies have demonstrated that terbutaline exerts a preferential effect on beta 2 -adrenergic receptors. While it is recognized that beta2-adrenergic receptors are the predominant receptors in bronchial smooth muscle, data indicate that there is a population of beta2-receptors in the human heart, existing in a concentration between 10% to 50%."（[DailyMed: terbutaline sulfate prescribing information, Chartwell RX, LLC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=859267c6-3d14-4123-9b9d-4fc248f09726)，版本日期 2025-12-10；查閱日期 2026-11-19）。就藥理類別而言，Terbutaline 屬於 β2 受體促效劑，其支氣管擴張作用理論上可緩解先天性氣道或肺部異常所伴隨的可逆性氣流受阻或喘鳴症狀。

但這種作用並不能矯正結構性缺陷。較高的預測分數比較可能反映模型中該藥與呼吸系統疾病節點的網絡鄰近性，而非針對此疾病的特異生物學機轉。現有資料中沒有任何對照研究在呼吸道畸形族群中評估此藥，因此證據僅為間接性，證據等級依規則判定為 L5。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT04278404](https://clinicaltrials.gov/study/NCT04278404) | N/A | 招募中 | 5000 | 評估兒童常用但研究不足藥物的藥動學、藥效學與安全性；可能提供兒童 terbutaline 暴露與安全資料，但未檢驗對呼吸道畸形的療效 |

## 文獻證據

以下文獻多與氣喘、支氣管炎或其他情況相關，並非直接研究呼吸道畸形。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [3281307](https://pubmed.ncbi.nlm.nih.gov/3281307/) | 1988 | RCT | Thorax | 比較皮下注射腎上腺素與 terbutaline 治療急性重度氣喘（20 例） |
| [1629507](https://pubmed.ncbi.nlm.nih.gov/1629507/) | 1992 | RCT | J Allergy Clin Immunol | 比較吸入 budesonide 與 terbutaline 對新診斷氣喘氣道發炎的影響 |
| [42303000](https://pubmed.ncbi.nlm.nih.gov/42303000/) | 2026 | Cohort | Respiratory Medicine | 評估嬰幼兒感染後細支氣管炎的肺功能與影像變化 |
| [1620986](https://pubmed.ncbi.nlm.nih.gov/1620986/) | 1992 | Cohort | Respiration | 慢性支氣管炎患者吸入 terbutaline 後呼吸阻抗異常可逆 |
| [12061354](https://pubmed.ncbi.nlm.nih.gov/12061354/) | 2002 | Cohort | Acta Paediatr | 學齡兒童中央氣道狹窄與氣喘的鑑別診斷 |
| [19254906](https://pubmed.ncbi.nlm.nih.gov/19254906/) | 2009 | Cohort | Arch Dis Child | Budesonide 改善有呼吸症狀嬰兒的氣道傳導度 |
| [11813927](https://pubmed.ncbi.nlm.nih.gov/11813927/) | 2001 | Case report | Cardiol Young | 口服 terbutaline 用於胎兒完全性房室傳導阻滯，初期可提高心室率 |
| [9628312](https://pubmed.ncbi.nlm.nih.gov/9628312/) | 1998 | 個案追蹤 | Acta Paediatr | 多發性異常合併低血鉀性麻痺，terbutaline 可部分緩解症狀 |
| [8327281](https://pubmed.ncbi.nlm.nih.gov/8327281/) | 1993 | 方法學研究 | Pediatr Pulmonol | 早產兒被動洩氣流速-容積曲線的非線性分析 |
| [6314736](https://pubmed.ncbi.nlm.nih.gov/6314736/) | 1983 | 未分類 | Acta Otolaryngol Suppl | β 腎上腺素促效劑可增強纖毛擺動與黏液纖毛運輸 |

## 香港上市資訊

香港含本藥成分的許可證皆為單方製劑，以下列出部分：

<!-- review:begin hk-lic-20261201s-terbutaline-1 -->

> **查核更正（2026-12-01）**：原文為「香港共有 19 張有效的單方許可證，以下列出 5 張：」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-terbutaline-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-48007 | TERBUTA TAB 2.5MG | 單一成分 | CHRISTO PHARM LTD | 有效 |
| HK-46514 | BALTIC-D TAB 2.5MG | 單一成分 | NATURAL HEALTH RESOURCES COMPANY LIMITED | 有效 |
| HK-49032 | VICKTALINE SYRUP 3MG/5ML | 單一成分 | VICKMANS LABORATORIES LTD | 有效 |
| HK-55764 | APT-TERBUTALINE SR TAB 5MG | 單一成分 | APT PHARMA LIMITED | 有效 |
| HK-64629 | BUTANYL NEBULISER SOLUTION 2.5MG/ML | 單一成分 | WINGS PHARMACEUTICAL LTD | 有效 |

上表列出其中 5 張（共 19 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-terbutaline-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Terbutaline 在資料中有 19 項註冊，其中 19 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | terbutaline sulfate | 19 |
| 註冊證持有商 | SYNCO (H.K.) LIMITED | 4 |
| 註冊證持有商 | CHRISTO PHARM LTD | 2 |
| 註冊證持有商 | APT PHARMA LIMITED | 2 |
| 註冊證持有商 | JEAN-MARIE PHARMACAL CO LTD | 2 |
| 註冊證持有商 | NATURAL HEALTH RESOURCES COMPANY LIMITED | 1 |
| 註冊證持有商 | 其餘 8 項 | 8 |
| 製劑類別 | 單一成分 | 19 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 19 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-terbutaline-1 -->

## 安全性考量

- **藥物交互作用**：資料中共有 100 筆交互作用記錄，主要例子包括：
  - 中度：Acarbose、Isometheptene、Famotidine、Epinephrine、Pioglitazone、Clarithromycin、Canagliflozin
  - 輕度：Hydrocortisone、Triamcinolone、Dexamethasone、Budesonide
- 其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何研究直接評估 terbutaline 用於呼吸道畸形，唯一的試驗是廣泛的兒童藥動學/安全性研究，文獻亦多為間接相關。β2 促效劑只能緩解症狀，無法處理結構缺陷，故證據等級為 L5。

**若要推進需要：**
- 取得詳細的作用機轉資料
- 取得香港許可證的仿單，確認警語、禁忌症與核准適應症
- 界定具體的目標族群（如合併可逆性氣道阻塞的先天性氣道異常），並設計針對該族群的臨床或真實世界研究
- 評估兒童族群的劑量與安全性（可參考 NCT04278404 的成果）

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: terbutaline sulfate prescribing information, Chartwell RX, LLC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=859267c6-3d14-4123-9b9d-4fc248f09726) |
| 2026-12-01 | 「19 張有效單方，列 5 張」→「皆為單方，列部分」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 19 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

