---
layout: default
title: Diphenylpyraline
parent: 僅模型預測 (L5)
nav_order: 284
drugbank_id: DB01146
evidence_level: L5
indication_count: 1
monitor_inn: "Diphenylpyraline"
predicted_indications: ["nasal cavity disease"]
last_modified_at: 2026-11-24
description: "Diphenylpyraline：預測新適應症為鼻腔疾病（證據等級 L5）。原適應症：知識圖譜記錄的關聯包括過敏性鼻炎、血管運動性鼻炎、咽炎、感冒、結膜炎、蕁麻疹、血管性水腫等"
---

# Diphenylpyraline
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

## Diphenylpyraline：從過敏性鼻炎等適應症到鼻腔疾病
{: .text-alpha }

## 一句話總結

Diphenylpyraline 是第一代 H1 抗組織胺藥物，知識圖譜中記錄的用途包括過敏性鼻炎、血管運動性鼻炎、感冒與蕁麻疹等。
TxGNN 模型預測它可能對**鼻腔疾病 (Nasal Cavity Disease)** 有效，
但目前**沒有臨床試驗與文獻**支持，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜記錄的關聯包括過敏性鼻炎、血管運動性鼻炎、咽炎、感冒、結膜炎、蕁麻疹、血管性水腫等（香港許可證未載明核准適應症文字） |
| 預測新適應症 | 鼻腔疾病 |
| TxGNN 預測分數 | 0.9915 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Diphenylpyraline 作用機轉（非官方翻譯）：「組織胺 H1 受體拮抗劑」。英文原文："Histamine H1 receptor antagonist"（[ChEMBL CHEMBL1564 (diphenylpyraline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1564)，CC BY-SA 3.0；查閱日期 2026-12-01）。根據已知資訊，Diphenylpyraline 屬於第一代 H1 抗組織胺藥物，同時具抗膽鹼作用。機轉上，阻斷 H1 受體與抗膽鹼作用可能減輕鼻黏膜發炎、流鼻水與鼻塞，因此理論上可用於鼻部相關疾病。

需要注意的是，「鼻腔疾病」是範圍較廣的分類，已涵蓋知識圖譜中記錄的過敏性鼻炎、血管運動性鼻炎與感冒等關聯。因此這項預測較像是對既有用途的泛化，而非明確的全新再利用方向，也未指出具體的鼻腔疾病亞型。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-52251 | SATO [COLD GO!] TAB | 複方 | SATO PHARMACEUTICAL (HK) CO LTD | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-diphenylpyraline-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Diphenylpyraline 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | caffeine; diphenylpyraline hydrochloride; guaifenesin; noscapine; paracetamol | 1 |
| 註冊證持有商 | SATO PHARMACEUTICAL (HK) CO LTD | 1 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-diphenylpyraline-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯（非仿單內容）**：高血壓、消化性潰瘍、良性前列腺增生、高眼壓、隅角閉鎖型青光眼、甲狀腺功能亢進（含 Graves 病、甲狀腺毒症）、膀胱頸阻塞。這些與第一代抗組織胺的抗膽鹼及擬交感相關風險一致，使用時需特別留意。

其餘警語、禁忌與藥物交互作用資料，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測僅來自模型（分數高，但無任何直接研究），證據等級為 L5。
- 「鼻腔疾病」與既有鼻炎相關用途高度重疊，新穎性有限；同時香港仿單的警語與禁忌資料尚缺，無法進行安全性篩選。

**若要推進需要：**
- 取得香港衛生署仿單，確認核准適應症、警語與禁忌。
- 補齊作用機轉資料（如 DrugBank）。
- 界定具體的鼻腔疾病亞型，並搜尋針對該疾病的臨床試驗與文獻。
- 針對高風險族群（如青光眼、前列腺肥大、高血壓患者）制定安全性評估。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1564 (diphenylpyraline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1564) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

