---
layout: default
title: Clidinium
parent: 僅模型預測 (L5)
nav_order: 208
drugbank_id: DB00771
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Clidinium"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "gastroduodenitis", "myasthenia gravis with thymus hyperplasia", "myasthenia, limb-girdle, autoimmune", "neonatal myasthenia gravis", "autoimmune disease of peripheral nervous system", "disease of receptor activity", "large intestine disease"]
description: "Clidinium：預測新適應症為馬尾症候群 (cauda equina syndrome)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Clidinium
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

## Clidinium: 馬尾症候群 (cauda equina syndrome)
{: .text-alpha }

## 一句話總結

Clidinium 是一種季銨類抗膽鹼（抗蕈毒鹼）藥物，主要作用於腸胃道的運動與分泌。
TxGNN 模型預測它可能對**馬尾症候群 (cauda equina syndrome)** 有效，
但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 馬尾症候群 (cauda equina syndrome) |
| TxGNN 預測分數 | 0.9993 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Clidinium 作用機轉（非官方翻譯）：「蕈毒鹼型乙醯膽鹼受體 M3 拮抗劑；蕈毒鹼型乙醯膽鹼受體 M1 拮抗劑」。英文原文："Muscarinic acetylcholine receptor M3 antagonist; Muscarinic acetylcholine receptor M1 antagonist"（[ChEMBL CHEMBL1200950 (clidinium bromide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200950)，CC BY-SA 3.0；查閱日期 2026-12-01）。根據已知資訊，Clidinium 屬於季銨類抗膽鹼藥物，透過阻斷蕈毒鹼受體降低平滑肌的運動與分泌。

理論上，馬尾症候群常伴隨膀胱與腸道功能障礙，抗膽鹼作用可能調節這些症狀。但這個推論屬於推測：馬尾症候群的根本問題是薦神經根受壓，需要手術減壓，Clidinium 並不處理這個病理。TxGNN 的高分是電腦運算的結果，沒有臨床資料佐證，也不應解讀為療效的證明。

此外，Clidinium 為季銨化合物，全身吸收有限，這也使其在神經系統相關情境中的可用性存疑。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-35045 | MEDOCALUM TAB | 複方 | STAR MEDICAL SUPPLIES LTD | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-clidinium-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Clidinium 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | chlordiazepoxide (as hydrochloride); clidinium bromide | 1 |
| 註冊證持有商 | STAR MEDICAL SUPPLIES LTD | 1 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-clidinium-1 -->

## 安全性考量

- **藥物交互作用**：已查詢到 100 筆交互作用紀錄，以下為部分主要項目，多屬中度：
  - 抗膽鹼類或有加成作用者：Aclidinium、Hyoscyamine、Amitriptyline、Amantadine
  - 中樞抑制或鴉片類：Fentanyl、Alfentanil、Codeine、Dihydrocodeine、Hydrocodone、Tramadol
  - 腸道運動抑制：Loperamide
  - 其他：Botulinum toxin type A、Phenylephrine、Acebutolol、Acetylcholine、Acrivastine、Phenyltoloxamine、酒精（Ethanol）
  - 輕度：Acetaminophen、Hydrochlorothiazide

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗或文獻直接研究 Clidinium 用於馬尾症候群，證據等級為 L5。
- 機轉上的連結僅為推測，且藥物無法處理壓迫性病理。

**若要推進需要：**
- 說明藥物作用機轉的詳細資料（MOA）
- 針對馬尾症候群相關膀胱、腸道症狀的臨床前或探索性研究
- 取得香港仿單的警語與禁忌資料，完成安全性評估
- 與已確立的抗膽鹼藥物（如 oxybutynin）比較，評估是否有額外價值

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1200950 (clidinium bromide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200950) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

