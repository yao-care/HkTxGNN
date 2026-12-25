---
layout: default
title: Rufinamide
parent: 僅模型預測 (L5)
nav_order: 792
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "RUFINAMIDE"
predicted_indications: ["perioral myoclonia with absences"]
description: "Rufinamide：預測新適應症為Perioral myoclonia with absences（證據等級 L5）。香港藥劑製品註冊：3 張（有效 3 張）"
---

# Rufinamide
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

## Rufinamide: Perioral myoclonia with absences
{: .text-alpha }

## 一句話總結

Rufinamide 是一種抗癲癇藥物，原本用於治療 Lennox-Gastaut 症候群。
但目前**沒有任何臨床試驗或文獻**支持，僅有模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Perioral myoclonia with absences |
| TxGNN 預測分數 | 0.9951 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Rufinamide 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Rufinamide發揮抗癲癇作用的確切機轉尚不明確。體外研究結果顯示，rufinamide的主要作用機轉為調節鈉離子通道的活性，特別是延長通道的不活化狀態。」英文原文："The precise mechanism(s) by which rufinamide exerts its antiepileptic effect is unknown. The results of in vitro studies suggest that the principal mechanism of action of rufinamide is modulation of the activity of sodium channels and, in particular, prolongation of the inactive state of the channel."（[DailyMed: Banzel (rufinamide) prescribing information, Eisai Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a3fa925-1abd-458a-bd57-4ae780a1ef2d)，版本日期 2022-12-15；查閱日期 2026-11-19）。根據藥理學一般知識，Rufinamide 是鈉離子通道調節劑，可延長電壓門控鈉離子通道的不活化狀態，已用於 Lennox-Gastaut 症候群這類嚴重的發展性與癲癇性腦病變。（此說明為一般藥理推論，非來自本次彙整的資料。）

FIRES 是發燒性感染後出現的難治性癲癇性腦病變，與 Lennox-Gastaut 症候群同樣有嚴重的癲癇發作表現，這是合理但未經證實的關聯。

不過，FIRES 的病程涉及神經發炎，單純阻斷鈉離子通道不一定能處理其發炎成因。TxGNN 分數雖高，但缺乏實際研究佐證，應視為提出假說的線索。

**其他預測適應症（皆為 L5、Hold）：**

| 排名 | 預測適應症 | TxGNN 分數 | 備註 |
|------|-----------|-----------|------|
| 2 | 口周肌陣攣伴失神發作 (Perioral myoclonia with absences) | 0.9951 | 失神發作主要由丘腦皮質 T 型鈣離子通道驅動，鈉離子通道阻斷劑可能使失神發作惡化，需留意安全性 |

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
| HK-64099 | INOVELON TABLETS 400MG | 單一成分 | EISAI (HONG KONG) COMPANY LIMITED | 有效 |
| HK-64097 | INOVELON TABLETS 100MG | 單一成分 | EISAI (HONG KONG) COMPANY LIMITED | 有效 |
| HK-64098 | INOVELON TABLETS 200MG | 單一成分 | EISAI (HONG KONG) COMPANY LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-rufinamide-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Rufinamide 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | rufinamide | 3 |
| 註冊證持有商 | EISAI (HONG KONG) COMPANY LIMITED | 3 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-rufinamide-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（非仿單內容）：肝衰竭、肝臟疾病、膽囊疾病、白血球低下、焦慮症、神經官能症、情緒低落症（dysthymic disorder）。
- **藥物交互作用**：共查得 100 筆，以下為其中部分中度 (Moderate) 交互作用：
  - 類固醇類：Hydrocortisone、Triamcinolone、Betamethasone、Prednisone
  - 維生素 D 類：Cholecalciferol、Calcifediol、Calcitriol
  - 中樞神經／鴉片類：Morphine、Difenoxin、Diphenoxylate、Dronabinol、Nabilone
  - 其他：Pioglitazone、Bupropion、Eliglustat、Naloxegol、Metoclopramide、Nitisinone、Ondansetron、Rolapitant
- 其餘安全性資訊（警語、禁忌症）請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 所有預測適應症皆僅有模型預測（L5），沒有臨床試驗或文獻佐證。
- FIRES 的發炎性病程與鈉離子通道機轉不完全吻合，部分其他預測適應症（如失神發作類）甚至有惡化風險。

**若要推進需要：**
- 取得 Rufinamide 的作用機轉資料，並完成機轉與 FIRES 病理的對應分析。
- 取得香港衛生署仿單，確認警語、禁忌症與核准適應症。
- 系統性檢索 FIRES 及相關癲癇症候群中使用 Rufinamide 的病例報告與觀察性研究。
- 針對失神發作類與非典型癲癇症候群，先評估鈉離子通道阻斷劑可能加重發作的風險。
- 若上述初步證據支持，再考慮設計探索性臨床研究。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Banzel (rufinamide) prescribing information, Eisai Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a3fa925-1abd-458a-bd57-4ae780a1ef2d) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

