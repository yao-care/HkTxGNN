---
layout: default
title: Risdiplam
parent: 僅模型預測 (L5)
nav_order: 778
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Risdiplam：預測新適應症為痤瘡 (acne)（證據等級 L5）。原適應症：資料未提供"
monitor_inn: "Risdiplam"
predicted_indications: ["acne (disease)"]
---

# Risdiplam
{: .fs-9 }

證據等級: **L5** | 預測適應症: **1** 個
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

## Risdiplam：從脊髓性肌肉萎縮症到痤瘡
{: .text-alpha }

## 一句話總結

Risdiplam 是一種 SMN2 前驅 mRNA 剪接調節劑，在香港已上市（品名 EVRYSDI 口服溶液用粉劑）。
TxGNN 模型預測它可能對**痤瘡 (acne)** 有效，預測分數很高。
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅屬模型推論。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 資料未提供（香港許可證未載明核准適應症文字） |
| 預測新適應症 | 痤瘡 (acne) |
| TxGNN 預測分數 | 0.9945 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Risdiplam 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Risdiplam 為一種運動神經元存活基因 2（SMN2）剪接修飾劑，設計用於治療因第 5q 號染色體突變導致 SMN 蛋白缺乏所引起之脊髓性肌肉萎縮症（SMA）患者。經由體外試驗及 SMA 基因轉殖動物模式研究顯示，risdiplam 可增加 SMN2 傳訊核糖核酸（mRNA）轉錄本中外顯子 7 的納入，並增加腦中全長 SMN 蛋白的生成。」英文原文："Risdiplam is a survival of motor neuron 2 (SMN2) splicing modifier designed to treat patients with spinal muscular atrophy (SMA) caused by mutations in chromosome 5q that lead to SMN protein deficiency. Using in vitro assays and studies in transgenic animal models of SMA, risdiplam was shown to increase exon 7 inclusion in SMN2 messenger ribonucleic acid (mRNA) transcripts and production of full-length SMN protein in the brain."（[DailyMed: Evrysdi (risdiplam) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eceb9a99-7191-4be5-87c3-0102707cf98e)，版本日期 2026-11-02；查閱日期 2026-11-19）。根據已知資訊，Risdiplam 是 SMN2 剪接調節劑，用於脊髓性肌肉萎縮症 (SMA)，其機轉是修正 SMN2 前驅 mRNA 的剪接，以提升功能性 SMN 蛋白的表現。

**這個預測的合理性很低。** 痤瘡的病理與皮脂分泌、痤瘡丙酸桿菌 (C. acnes) 定植、毛囊角化異常及發炎有關。目前沒有任何資料顯示 SMN2 剪接調節與這些機轉有關。此分數來自 TxGNN 模型（深度學習），較可能反映模型學到的相關疾病間的相似性，而非生物學證據。

此外，Risdiplam 在仿單中有皮疹等皮膚相關不良反應的報告，這與預期的療效方向不一致。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-67230 | EVRYSDI POWDER FOR ORAL SOLUTION 0.75MG/ML | 單一成分 | ROCHE HONG KONG LIMITED | 有效 |

上表列出其中 1 張（共 2 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-risdiplam-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Risdiplam 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | risdiplam | 2 |
| 註冊證持有商 | ROCHE HONG KONG LIMITED | 2 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-risdiplam-1 -->

## 安全性考量

- **藥物交互作用**：已查詢到 2 項中度交互作用（資料來源：DDInter）
  - Metformin（中度）
  - Methylnaltrexone（中度）

其他警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高（0.9945），但沒有任何臨床試驗或文獻佐證，機轉上也找不到與痤瘡的關聯，證據等級僅為 L5。
- 現有的仿單資料（警語、禁忌症）與作用機轉資料不完整，無法進入安全性篩選。

**若要推進需要：**
- 補齊 Risdiplam 的作用機轉資料，再評估與痤瘡病理的可能關聯
- 取得香港衛生署的仿單，確認警語、禁忌症與核准適應症
- 進行前臨床或機轉研究，例如皮脂腺細胞或痤瘡相關模型，檢驗是否有任何生物學訊號
- 確認給藥途徑的相容性（痤瘡常用外用治療，而 Risdiplam 目前僅有口服劑型）
- 在沒有上述支持證據之前，不建議投入資源

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Evrysdi (risdiplam) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eceb9a99-7191-4be5-87c3-0102707cf98e) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

