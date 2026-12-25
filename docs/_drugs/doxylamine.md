---
layout: default
title: Doxylamine
parent: 僅模型預測 (L5)
nav_order: 300
drugbank_id: DB00366
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Doxylamine"
predicted_indications: ["nasal cavity disease"]
description: "Doxylamine：預測新適應症為Nasal cavity disease（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Doxylamine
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

## Doxylamine: Nasal cavity disease
{: .text-alpha }

## 一句話總結

Doxylamine 是第一代 H1 抗組織胺藥，原本用於過敏性鼻炎、感冒、蕁麻疹和血管性水腫等症狀。
目前**沒有直接的臨床試驗或文獻**支持，僅有模型預測與藥理類別推論。這個預測與既有適應症高度重疊，比較像是原有適應症的延伸，而非真正的新用途。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Nasal cavity disease |
| TxGNN 預測分數 | 0.9936 |
| 證據等級 | L5（僅有類別層級的機轉推論，無直接研究；目前無實際研究支持） |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Doxylamine 作用機轉（非官方翻譯）：「組織胺 H1 受體拮抗劑」。英文原文："Histamine H1 receptor antagonist"（[ChEMBL CHEMBL1200392 (doxylamine succinate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200392)，CC BY-SA 3.0；查閱日期 2026-12-01）。根據已知資訊，Doxylamine 是第一代 H1 抗組織胺藥，具有抗組織胺與抗膽鹼（抗蕈毒鹼）作用。其在過敏性疾病與上呼吸道症狀中的療效已有類別層級的認知，機轉上可能適用於過敏性蕁麻疹。

過敏性蕁麻疹由組織胺介導，阻斷 H1 受體在機轉上是合理的。

其他排名較前的預測也有類似情形：

- **鼻腔疾病（0.9936）**：範圍很廣，與過敏性鼻炎、感冒重疊，H1 阻斷與抗膽鹼作用可能緩解流鼻水、打噴嚏，但缺乏明確的疾病目標。
- 第一代藥物的鎮靜與抗膽鹼副作用相對不利。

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
| HK-62427 | MESLEP TABLET 25MG | 單一成分 | JULIUS CHEN & COMPANY (HK) LIMITED | 有效 |
| HK-45391 | SOMINAR TAB 25MG | 單一成分 | DELTAPHARM LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證均為單方製劑。

<!-- review:begin hk-lic-20261201s-doxylamine-1 -->

> **查核更正（2026-12-01）**：原文為「兩張許可證均為單方製劑、現行有效。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-doxylamine-1 -->

---

<!-- review:begin hk-lf-20261225-doxylamine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Doxylamine 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | doxylamine succinate | 2 |
| 註冊證持有商 | JULIUS CHEN & COMPANY (HK) LIMITED | 1 |
| 註冊證持有商 | DELTAPHARM LIMITED | 1 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-doxylamine-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病（非仿單內容，僅供參考）**：高血壓、肝衰竭／肝病、胰臟炎、膽囊疾病、消化性潰瘍、糖尿病與酮酸中毒、良性前列腺增生、膀胱頸阻塞、物質濫用／依賴、冠狀動脈疾病、心肌梗塞、動脈粥樣硬化、青光眼（閉角型）與高眼壓、對乙醯胺酚中毒、甲狀腺功能亢進（含 Graves 病）、血紅蛋白病、心室心搏過速。
- **藥物交互作用**：資料庫共有 100 筆交互作用紀錄，以下為其中列出的主要項目：
  - **重大 (Major)**：氯化鉀 (Potassium chloride)、檸檬酸鉀 (Potassium citrate)
  - **中度 (Moderate)**：多種抗膽鹼藥物（Hyoscyamine、Atropine、Scopolamine、Glycopyrronium、Dicyclomine、Propantheline 等）、鴉片類（Morphine、Opium）、Loperamide、Metoclopramide、Dronabinol、Nabilone、Eluxadoline
  - 與其他中樞抑制或抗膽鹼藥物併用，可能加重嗜睡與抗膽鹼作用。

香港仿單的警語與禁忌資料尚未取得，詳細內容請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測與 Doxylamine 既有的蕁麻疹適應症高度重疊，並非真正的再利用機會，且沒有任何直接的臨床試驗或文獻支持。
- 指引偏好第二代抗組織胺藥，第一代藥物的鎮靜與抗膽鹼副作用不利，加上香港仿單安全性資料尚未取得。

**若要推進需要：**
- 取得香港衛生署仿單，確認核准適應症、警語與禁忌（目前為阻礙性資料缺口）
- 補充詳細的作用機轉資料（DrugBank）
- 搜尋 Doxylamine 用於各類蕁麻疹的臨床試驗與文獻，並與第二代抗組織胺藥比較
- 釐清此預測相對於既有適應症的實際新增價值

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-12-01 修訂，前版保留於紀錄） | [ChEMBL CHEMBL1200392 (doxylamine succinate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200392) |
| 2026-12-01 | 「兩張均單方、現行有效」→「上表所列均為單方」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

