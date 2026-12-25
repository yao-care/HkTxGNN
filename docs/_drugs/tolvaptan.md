---
layout: default
title: Tolvaptan
parent: 僅模型預測 (L5)
nav_order: 889
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Tolvaptan"
predicted_indications: ["renal-hepatic-pancreatic dysplasia", "karyomegalic interstitial nephritis", "thoracic malformation", "Joubert syndrome with renal defect", "adult familial nephronophthisis-spastic quadriparesia syndrome", "Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature"]
description: "Tolvaptan：預測新適應症為Renal-hepatic-pancreatic dysplasia（證據等級 L5）。香港藥劑製品註冊：7 張（有效 7 張）"
---

# Tolvaptan
{: .fs-9 }

證據等級: **L5** | 預測適應症: **9** 個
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

## Tolvaptan: Renal-hepatic-pancreatic dysplasia
{: .text-alpha }

## 一句話總結

Tolvaptan 是選擇性血管加壓素 V2 受體拮抗劑，原本用於抗利尿激素不適當分泌症候群（SIADH）及多囊腎病變。
目前有 **0 個臨床試驗登記**，但有 **19 篇文獻**支持這個方向，其中包含 2 篇關鍵的 Phase 3 RCT（TEMPO 3:4、REPRISE）。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Renal-hepatic-pancreatic dysplasia |
| TxGNN 預測分數 | 0.9998 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 7 張／共 7 張） |
| 許可證數 | 7 張（有效 7 張） |
| 建議決策 | Proceed with Guardrails |

> 說明：此預測屬於藥物原有適應症範圍（多囊腎病變），較接近對模型預測的驗證，而非真正的跨疾病再利用。

## 為什麼這個預測合理？

根據美國 FDA 核准的 Tolvaptan 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Tolvaptan 是一種選擇性血管加壓素 V 2 受體拮抗劑，其對 V 2 受體的親和力為天然精胺酸血管加壓素（AVP）的 1.8 倍。Tolvaptan 對 V 2 受體的親和力為對 V 1a 受體的 29 倍。」英文原文："Tolvaptan is a selective vasopressin V 2 -receptor antagonist with an affinity for the V 2 -receptor that is 1.8 times that of native arginine vasopressin (AVP). Tolvaptan affinity for the V 2 -receptor is 29 times that for the V 1a -receptor."（[DailyMed: Jynarque (tolvaptan) prescribing information, Otsuka America Pharmaceutical, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3febc0a1-9e5a-4ce0-843d-210f21d862c4)，版本日期 2026-09-30；查閱日期 2026-11-19）。根據文獻與已知藥理，Tolvaptan 為選擇性血管加壓素 V2 受體拮抗劑。在多囊腎病變中，血管加壓素驅動的 cAMP 訊號會促進囊腫生長與液體分泌；阻斷 V2 受體可降低 cAMP，進而減緩囊腫擴大。

原適應症（SIADH）與新預測適應症（多囊腎病變）都和 V2 受體路徑相關，而多囊腎病變本身也已列於 Tolvaptan 的原適應症中。TEMPO 3:4（PMID 23121377）及 REPRISE（PMID 29105594）兩項關鍵 Phase 3 試驗已在體顯性多囊腎病（ADPKD）驗證其效果。

需注意：PKD3（GANAB）是罕見的基因亞型，亞型專屬資料有限；多囊肝部分在現有資料中沒有 Tolvaptan 的直接療效證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [23121377](https://pubmed.ncbi.nlm.nih.gov/23121377/) | 2012 | RCT | N Engl J Med | TEMPO 3:4：Tolvaptan 用於 ADPKD，V2 受體拮抗劑可抑制囊腫生長、減緩腎功能下降 |
| [29105594](https://pubmed.ncbi.nlm.nih.gov/29105594/) | 2017 | RCT | N Engl J Med | REPRISE：Tolvaptan 用於較晚期 ADPKD 患者 |
| [39356039](https://pubmed.ncbi.nlm.nih.gov/39356039/) | 2024 | 系統性回顧 | Cochrane Database Syst Rev | 評估預防 ADPKD 進展的介入措施 |
| [40126492](https://pubmed.ncbi.nlm.nih.gov/40126492/) | 2025 | Review | JAMA | ADPKD 綜述，為最常見的遺傳性腎病 |
| [40268755](https://pubmed.ncbi.nlm.nih.gov/40268755/) | 2025 | Review | Renal Failure | ADPKD 近期遺傳與臨床進展概述 |
| [40726372](https://pubmed.ncbi.nlm.nih.gov/40726372/) | 2025 | Review | Curr Opin Nephrol Hypertens | Tolvaptan 之外的 ADPKD 新療法；Tolvaptan 仍是唯一獲 FDA 核准的疾病進展治療 |
| [41771281](https://pubmed.ncbi.nlm.nih.gov/41771281/) | 2026 | Review | Lancet | Tolvaptan 為疾病修飾治療的證據充分，支持高風險族群早期使用 |
| [40844441](https://pubmed.ncbi.nlm.nih.gov/40844441/) | 2025 | Review | Am J Kidney Dis | ADPKD 核心課程，說明適合疾病修飾治療的族群 |
| [35487607](https://pubmed.ncbi.nlm.nih.gov/35487607/) | 2022 | Review | Clin Liver Dis | 多囊腎／肝病；Tolvaptan 可減緩腎功能惡化與囊腫生長 |
| [32392574](https://pubmed.ncbi.nlm.nih.gov/32392574/) | 2021 | 文獻回顧 | Pediatr Res | 探討 Tolvaptan 用於快速進展的青少年與年輕成人 ADPKD |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-59911 | SAMSCA TAB 30MG | 單一成分 | OTSUKA PHARMACEUTICAL (H.K.) LIMITED | 有效 |
| HK-59910 | SAMSCA TAB 15MG | 單一成分 | OTSUKA PHARMACEUTICAL (H.K.) LIMITED | 有效 |
| HK-65098 | JINARC TABLETS 30MG | 單一成分 | OTSUKA PHARMACEUTICAL (H.K.) LIMITED | 有效 |
| HK-65099 | JINARC TABLETS 90MG + 30MG | 單一成分 | OTSUKA PHARMACEUTICAL (H.K.) LIMITED | 有效 |
| HK-65100 | JINARC TABLETS 45MG + 15MG | 單一成分 | OTSUKA PHARMACEUTICAL (H.K.) LIMITED | 有效 |

上表列出其中 5 張（共 7 張）。

<!-- licenses:end -->

以上為部分許可證，其餘包括 HK-65101（JINARC 15MG）與 HK-65102（JINARC 60MG + 30MG），皆由大塚製藥（香港）持有。

<!-- review:begin hk-lic-20261201s-tolvaptan-2 -->

> **查核更正（2026-12-01）**：原文為「以上為 7 張有效許可證中的 5 張，」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-tolvaptan-2 -->

<!-- review:begin hk-lf-20261225-tolvaptan-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Tolvaptan 在資料中有 7 項註冊，其中 7 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | tolvaptan | 7 |
| 註冊證持有商 | OTSUKA PHARMACEUTICAL (H.K.) LIMITED | 7 |
| 製劑類別 | 單一成分 | 7 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 7 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-tolvaptan-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病（非仿單文字）**：肝衰竭、肝硬化、物質濫用／依賴、活動性消化性潰瘍、脫髓鞘疾病。
- **藥物交互作用**：共查得 100 筆，以下為部分範例：
  - 重大（Major）：Clarithromycin
  - 中度（Moderate）：Aprepitant、Dexamethasone、Empagliflozin、Rifaximin、Rolapitant、Miconazole，以及多種鉀製劑（檸檬酸鉀、碳酸氫鉀、氯化鉀、葡萄糖酸鉀）
- **臨床注意事項（來自文獻與評估）**：需監測藥物性肝損傷（類 REMS 肝功能檢測），並處理排水利尿（aquaresis）相關不良反應。

其餘警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 已有 TEMPO 3:4 與 REPRISE 兩項 Phase 3 RCT，加上 Cochrane 系統性回顧及多篇指引層級綜述，支持 Tolvaptan 用於多囊腎病變；香港的註冊情況見本頁快速總覽與許可證表。
- 肝毒性風險與 PKD3 亞型、多囊肝部分的證據缺口，需要保護性措施。

<!-- review:begin hk-lic-20261201s-tolvaptan-1 -->

> **查核更正（2026-12-01）**：原文為「已有 TEMPO 3:4 與 REPRISE 兩項 Phase 3 RCT，加上 Cochrane 系統性回顧及多篇指引層級綜述，支持 Tolvaptan 用於多囊腎病變，且香港已有 7 張有效許可證。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-tolvaptan-1 -->

**若要推進需要：**
- 取得香港衛生署仿單的警語與禁忌資料（目前為阻擋性缺口）
- 補充詳細作用機轉資料（可由 DrugBank 取得）
- 建立肝功能監測計畫（含肝損傷篩檢與停藥條件）
- 蒐集 PKD3（GANAB）亞型及多囊肝部分的專屬證據
- 確認香港許可證的核准適應症文字，以釐清與預測適應症的對應關係

---

**其他預測適應症備註：** 排名第 2 至第 10 的預測（如腎肝胰發育不良、核巨大間質性腎炎、胸腔畸形、Joubert 症候群伴腎缺陷等）多數僅有模型預測、缺乏臨床證據（L4–L5），建議暫列為 Hold 或研究問題。其中 Joubert 症候群伴腎缺陷因與多囊腎病變共有 cAMP／纖毛病變生物學，可作為後續前臨床研究的方向。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Jynarque (tolvaptan) prescribing information, Otsuka America Pharmaceutical, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3febc0a1-9e5a-4ce0-843d-210f21d862c4) |
| 2026-12-01 | 「且香港已有 7 張有效許可證」→ 註冊情況指向快速總覽與許可證表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-01 | 「7 張有效許可證中的 5 張」→「部分許可證」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 7 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

