---
layout: default
title: Phenobarbital
parent: 僅模型預測 (L5)
nav_order: 688
drugbank_id: DB01174
evidence_level: L5
indication_count: 3
monitor_inn: "PHENOBARBITAL"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia", "beta-ketothiolase deficiency"]
last_modified_at: 2026-11-24
description: "Phenobarbital：預測新適應症為三叉神經腫瘤 (Trigeminal Nerve Neoplasm)（證據等級 L5）。原適應症：香港許可證未載明核准適應症文字"
---

# Phenobarbital
{: .fs-9 }

證據等級: **L5** | 預測適應症: **3** 個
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

## Phenobarbital：從癲癇到三叉神經腫瘤
{: .text-alpha }

## 一句話總結

Phenobarbital（苯巴比妥）是長期使用的巴比妥類抗癲癇藥，知識圖譜中記錄的相關用途以癲癇與偏頭痛類疾病為主。
TxGNN 模型預測它可能對**三叉神經腫瘤 (Trigeminal Nerve Neoplasm)** 有效，但目前**沒有任何臨床試驗**，僅有 **1 篇**不直接相關的文獻（Sturge-Weber 症候群病例系列），證據非常薄弱。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證未載明核准適應症文字；知識圖譜中記錄的相關疾病包括癲癇、偏頭痛、Lennox-Gastaut 症候群等 |
| 預測新適應症 | 三叉神經腫瘤 (Trigeminal Nerve Neoplasm) |
| TxGNN 預測分數 | 0.9996 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效 4 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Phenobarbital 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Phenobarbital治療新生兒癲癇發作的確切作用機轉尚未完全明瞭，但一般認為其涉及透過作用於GABA A受體而增強突觸抑制。」英文原文："The precise mechanism of action for phenobarbital for the treatment of neonatal seizures is not fully understood, but it is thought to involve potentiation of synaptic inhibition through an action on the GABA A receptor."（[DailyMed: Sezaby (phenobarbital sodium) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8c7d0402-4977-4c25-bc4b-11db91339e9a)，版本日期 2026-10-23；查閱日期 2026-11-19）。一般已知 Phenobarbital 是 GABA-A 受體的正向異位調節劑，可增強抑制性神經傳導、抑制神經元過度興奮，因此用於癲癇控制。

然而，這種機轉與抗腫瘤作用沒有已知的關聯。Phenobarbital 對三叉神經腫瘤沒有已知的抗腫瘤活性。唯一檢索到的文獻談的是 Sturge-Weber 症候群（一種伴隨癲癇的神經皮膚血管疾病），並非腫瘤。因此這個高分預測的分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，並非生物學證據。最多只能推測它可用於處理腫瘤相關癲癇，屬於症狀控制，並非治療腫瘤本身。

另外兩個預測（三叉神經痛、β-酮硫解酶缺乏症）同樣缺乏直接證據：前者的文獻多半在談 carbamazepine，後者則沒有任何研究。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [9157801](https://pubmed.ncbi.nlm.nih.gov/9157801/) | 1997 | 病例系列 | Anales espanoles de pediatria | 回顧 14 例 Sturge-Weber 症候群的臨床特徵與治療反應；該病不是腫瘤，與預測疾病無直接關聯 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-43727 | UNI-FENO SYRUP 15MG/5ML | 單一成分 | UNIVERSAL PHARMACEUTICAL LABORATORIES, LIMITED | 有效 |
| HK-45682 | PHENOBARBITONE SOD. INJ 200MG/ML | 單一成分 | THE INTERNATIONAL MEDICAL COMPANY LIMITED | 有效 |
| HK-04992 | PHENOBARBITONE TAB 60MG | 單一成分 | SYNCO (H.K.) LIMITED | 有效 |
| HK-04966 | PHENOBARBITONE TAB 30MG | 單一成分 | SYNCO (H.K.) LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-phenobarbital-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Phenobarbital 在資料中有 4 項註冊，其中 4 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | phenobarbital sodium | 2 |
| 有效成分組合（註冊名單原文） | phenobarbital | 2 |
| 註冊證持有商 | SYNCO (H.K.) LIMITED | 2 |
| 註冊證持有商 | UNIVERSAL PHARMACEUTICAL LABORATORIES, LIMITED | 1 |
| 註冊證持有商 | THE INTERNATIONAL MEDICAL COMPANY LIMITED | 1 |
| 製劑類別 | 單一成分 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 4 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-phenobarbital-1 -->

## 安全性考量

- **知識圖譜中記錄的禁忌關聯（非仿單內容）**：高血壓、肝衰竭／肝病、慢性阻塞性肺病、卟啉症、腎臟病、血小板低下、高血糖、甲狀腺功能低下、消化性潰瘍、全身性紅斑狼瘡、精神疾病等。
- **藥物交互作用**（共查得 100 筆，以下為部分）：
  - 嚴重 (Major)：Morphine、Morphine（脂質體）、Eliglustat、Naldemedine、Naloxegol、Rolapitant
  - 中度 (Moderate)：Doxycycline、Hydrocortisone、Dexamethasone、Prednisone、Pioglitazone、Bupropion、Aprepitant、Metronidazole 等

詳細警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高，但屬於網絡推論；沒有臨床試驗，也沒有直接研究三叉神經腫瘤的文獻，且機轉上無合理的抗腫瘤依據，證據等級僅為 L5。

**若要推進需要：**
- 取得直接探討 Phenobarbital 與三叉神經腫瘤的研究證據
- 補充作用機轉資料，並評估是否僅能作為腫瘤相關癲癇的症狀處理
- 取得香港許可證的核准適應症與仿單警語、禁忌
- 若轉向「三叉神經痛」，需有 Phenobarbital 專屬的對照研究，並與 carbamazepine 等既有選擇比較，同時評估其酵素誘導造成的交互作用與鎮靜、依賴風險

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Sezaby (phenobarbital sodium) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8c7d0402-4977-4c25-bc4b-11db91339e9a) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 4 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

