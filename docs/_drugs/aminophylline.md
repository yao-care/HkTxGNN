---
layout: default
title: Aminophylline
parent: 中證據等級 (L3-L4)
nav_order: 53
evidence_level: L4
indication_count: 9
last_modified_at: 2026-11-24
description: "Aminophylline：預測新適應症為偏頭痛 (Migraine Disorder)（證據等級 L4）。原適應症：目前許可證資料未載明"
monitor_inn: "AMINOPHYLLINE"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "atrophoderma vermiculata", "ulerythema ophryogenesis", "Prinzmetal angina", "pulmonary hypertension", "sciatic neuropathy", "hyperthyroidism", "kyphoscoliotic heart disease"]
---

# Aminophylline
{: .fs-9 }

證據等級: **L4** | 預測適應症: **9** 個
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

## Aminophylline：從（原適應症未載明）到偏頭痛
{: .text-alpha }

## 一句話總結

Aminophylline（胺茶鹼）是一種注射用的甲基黃嘌呤類藥物，香港的註冊張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表，但目前資料中未載明核准適應症。
TxGNN 模型預測它可能對**偏頭痛 (Migraine Disorder)** 有效，目前**沒有臨床試驗**，僅有 **4 篇相關文獻**（1 篇 2023 年綜述、其餘為病例報告或間接資料），證據偏弱。

<!-- review:begin hk-lic-20261201s-aminophylline-1 -->

> **查核更正（2026-12-01）**：原文為「Aminophylline（胺茶鹼）是一種注射用的甲基黃嘌呤類藥物，在香港已有 2 張有效許可證，但目前資料中未載明核准適應症。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-aminophylline-1 -->

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 目前許可證資料未載明 |
| 預測新適應症 | 偏頭痛 (Migraine Disorder) |
| TxGNN 預測分數 | 0.9988 |
| 證據等級 | L4 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Aminophylline 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Theophylline 在可逆性阻塞病人的呼吸道中具有兩種不同的作用：平滑肌鬆弛（即支氣管擴張），以及抑制呼吸道對刺激的反應（即非支氣管擴張性的預防作用）。」英文原文："Theophylline has two distinct actions in the airways of patients with reversible obstruction; smooth muscle relaxation (i.e., bronchodilation) and suppression of the response of the airways to stimuli (i.e., nonbronchodilator prophylactic effects)."（[DailyMed: aminophylline prescribing information, Medical Purchasing Solutions, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=52bbc6cd-4baf-7859-e063-6394a90ac87d)，版本日期 2026-05-26；查閱日期 2026-11-19）。根據文獻，Aminophylline 是非選擇性腺苷受體拮抗劑，同時也是磷酸二酯酶抑制劑。

偏頭痛的病理機轉尚未完全釐清，但有研究認為可能與腦能量代謝受損及腺苷濃度異常升高有關。腺苷訊號與三叉神經血管活化及腦血管擴張有關，因此以 Aminophylline 阻斷腺苷受體，在機轉上有可能緩解症狀。2023 年有一篇專文討論 Aminophylline 在疼痛與偏頭痛的應用，指出它對疼痛（尤其是硬脊膜穿刺後頭痛）可能有明顯緩解效果。

不過，其他佐證都是間接的：例如 regadenoson（腺苷 A2A 受體促效劑）誘發偏頭痛的病例，以及腺苷過量導致「心臟型偏頭痛」的個案。這些資料只能說明腺苷拮抗「可能」有保護作用，尚不足以證明療效。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [38059379](https://pubmed.ncbi.nlm.nih.gov/38059379/) | 2023 | Review | Pain management | 偏頭痛可能與腦能量代謝受損及腺苷過高有關；Aminophylline 作為腺苷拮抗劑，對疼痛（特別是硬脊膜穿刺後頭痛）可能有療效 |
| [34308528](https://pubmed.ncbi.nlm.nih.gov/34308528/) | 2022 | Case report | J Nucl Cardiol | Regadenoson（腺苷 A2A 促效劑）誘發偏動性偏頭痛發作，間接支持腺苷參與偏頭痛 |
| [7728647](https://pubmed.ncbi.nlm.nih.gov/7728647/) | 1995 | Case report | Can J Cardiol | 腺苷效應過強導致的 X 症候群（心臟型偏頭痛），間接相關 |
| [14168418](https://pubmed.ncbi.nlm.nih.gov/14168418/) | 1964 | Review | Aggiornamenti clinicoterapeutici | 頭痛相關舊文獻，無摘要可供判讀 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-06484 | AMINOPHYLLINE INJ 250MG/10ML | 單一成分 | ATLANTIC PHARMACEUTICAL LIMITED | 有效 |
| HK-59560 | AMINOPHYLLINE INJ 250MG/10ML | 單一成分 | SINO-ASIA PHARMACEUTICAL SUPPLIES LTD | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-aminophylline-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Aminophylline 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | aminophylline | 2 |
| 註冊證持有商 | ATLANTIC PHARMACEUTICAL LIMITED | 1 |
| 註冊證持有商 | SINO-ASIA PHARMACEUTICAL SUPPLIES LTD | 1 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-aminophylline-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共收錄 100 筆交互作用，以下為部分代表：
  - **重大 (Major)**：Bupropion
  - **中度 (Moderate)**：Famotidine、Ranitidine、Cimetidine、Nizatidine（H2 受體拮抗劑）；Doxycycline、Tetracycline、Minocycline、Clarithromycin（抗生素）；Hydrocortisone、Dexamethasone、Betamethasone、Triamcinolone、Budesonide（皮質類固醇）
  - **輕微 (Minor)**：Lansoprazole

其他警語與禁忌症請參考原廠仿單。

另外，在其他預測適應症的文獻中也出現值得留意的信號：Aminophylline 在變異型心絞痛（Prinzmetal angina）患者中曾被報告誘發冠狀動脈痙攣；在甲狀腺機能亢進患者中，茶鹼類藥物可能加重震顫。若未來對偏頭痛族群進行研究，需特別留意心血管疾病與甲狀腺疾病患者。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 偏頭痛的預測分數雖高，但沒有任何臨床試驗，文獻多為綜述、病例報告與間接機轉資料，屬於「研究問題」階段，尚不足以推進。
- 香港許可證資料缺少核准適應症與仿單安全性資訊，無法進行完整的安全性篩選。

**若要推進需要：**
- 取得香港衛生署仿單，補齊核准適應症、警語與禁忌症
- 補充詳細的作用機轉資料（例如 DrugBank）
- 針對偏頭痛（尤其是急性發作或硬脊膜穿刺後頭痛）設計小型隨機對照試驗
- 評估注射劑型用於偏頭痛的可行性，並建立心血管、甲狀腺疾病患者的排除與監測計畫
- 針對茶鹼治療窗窄的特性，規劃血中濃度監測

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: aminophylline prescribing information, Medical Purchasing Solutions, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=52bbc6cd-4baf-7859-e063-6394a90ac87d) |
| 2026-12-01 | 「已有 2 張有效許可證」→ 指向快速總覽與許可證表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

