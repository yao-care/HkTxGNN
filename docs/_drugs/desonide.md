---
layout: default
title: Desonide
parent: 僅模型預測 (L5)
nav_order: 261
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "DESONIDE"
predicted_indications: ["polyp of vocal cord", "polyp of middle ear", "polyp of external auditory canal", "polyp of frontal sinus", "polyp of ureter", "polyp of vulva", "fibroepithelial polyp", "neoplastic polyp", "epulis", "uterine polyp"]
description: "Desonide：預測新適應症為聲帶息肉 (polyp of vocal cord)（證據等級 L5）。香港藥劑製品註冊：5 張（有效 5 張）"
---

# Desonide
{: .fs-9 }

證據等級: **L5** | 預測適應症: **10** 個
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

## Desonide: 聲帶息肉 (polyp of vocal cord)
{: .text-alpha }

## 一句話總結

Desonide 是一種低效價的外用皮質類固醇，原本用於濕疹、皮膚炎等發炎性皮膚疾病。
TxGNN 模型預測它可能對**聲帶息肉 (Polyp of Vocal Cord)** 有效，但目前**沒有任何臨床試驗或文獻**支持，僅為模型運算的預測結果。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 聲帶息肉 (polyp of vocal cord) |
| TxGNN 預測分數 | 0.9991 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 5 張／共 5 張） |
| 許可證數 | 5 張（有效 5 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Desonide 作用機轉（非官方翻譯）：「糖皮質激素受體促效劑」。英文原文："Glucocorticoid receptor agonist"（[ChEMBL CHEMBL1201109 (desonide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201109)，CC BY-SA 3.0；查閱日期 2026-12-01）。根據已知資訊，Desonide 是低效價外用皮質類固醇，具有抗發炎作用，已用於濕疹、脂漏性皮膚炎等發炎性皮膚疾病。

聲帶息肉部分與發聲創傷和胃食道逆流引起的發炎、水腫有關，因此皮質類固醇的抗發炎作用在理論上有可能派上用場。

但這個關聯性相當薄弱：Desonide 僅有皮膚外用劑型（乳膏、軟膏、乳液等），沒有可送達喉部的給藥途徑。此外，排名前 10 的預測都是各種「息肉」類疾病（如耳道、中耳、輸尿管、子宮、腫瘤性息肉），分數幾乎相同，這些分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據。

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
| HK-62833 | EZENIDE LOTION 0.05% W/W | 單一成分 | TAISHO PHARMACEUTICAL (HK) LTD | 有效 |
| HK-64568 | DESOLEX OINTMENT 0.05%W/W | 單一成分 | HEALTHCARE PHARMASCIENCE LIMITED | 有效 |
| HK-64567 | DESOLEX CREAM 0.05%W/W | 單一成分 | HEALTHCARE PHARMASCIENCE LIMITED | 有效 |
| HK-68532 | DESONIDE CREAM 0.05% W/W | 單一成分 | BRIGHT FUTURE PHARMACEUTICALS FACTORY O/B BRIGHT FUTURE PHARMACEUTICAL… | 有效 |
| HK-38870 | DESOWEN LOTION 0.05% | 單一成分 | GALDERMA HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-desonide-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Desonide 在資料中有 5 項註冊，其中 5 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | desonide | 5 |
| 註冊證持有商 | HEALTHCARE PHARMASCIENCE LIMITED | 2 |
| 註冊證持有商 | TAISHO PHARMACEUTICAL (HK) LTD | 1 |
| 註冊證持有商 | BRIGHT FUTURE PHARMACEUTICALS FACTORY O/B BRIGHT FUTURE PHARMACEUTICAL LABORATORIES LIMITED | 1 |
| 註冊證持有商 | GALDERMA HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 5 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 5 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-desonide-1 -->

## 安全性考量

- **知識圖譜中的禁忌疾病關聯**（來自 TxGNN 知識圖譜，非仿單內容）：高血壓、癲癇、肝臟疾病、膽囊疾病、高血糖、麻疹、充血性心衰竭、單純皰疹病毒性角膜炎、腦下垂體功能低下及相關生長激素缺乏症、低促性腺激素性性腺功能低下（含 Kallmann 症候群）、Sheehan 症候群，以及部分尿素循環障礙（如 CPS I 缺乏症、高精胺酸血症、瓜胺酸血症）等。這些多半是全身性皮質類固醇的類別效應，外用低效價製劑的實際相關性需對照仿單判斷。

其餘安全性資訊（警語、禁忌症、藥物交互作用）請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 目前僅有模型預測（L5），沒有臨床試驗或文獻支持；Desonide 只有皮膚外用劑型，無法送達聲帶，且高分來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據。
- 其他排名前 10 的息肉類預測同樣缺乏證據，目前沒有足夠理由推進任何一項。

**若要推進需要：**
- 確認給藥途徑的可行性（目前無喉部、耳部、鼻竇等非皮膚劑型）
- 針對聲帶息肉進行文獻與臨床試驗檢索，並與現行標準治療（噪音治療、手術、吸入或全身性類固醇）比較
- 補充 Desonide 的作用機轉資料與香港仿單的警語、禁忌症
- 若仍想探索，可考慮優先評估與原適應症較接近的皮膚相關預測（如外耳道、外陰部病變），並先以前臨床或小規模研究驗證

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-12-01 修訂，前版保留於紀錄） | [ChEMBL CHEMBL1201109 (desonide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201109) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 5 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

