---
layout: default
title: Cefditoren
parent: 僅模型預測 (L5)
nav_order: 170
evidence_level: L5
indication_count: 1
monitor_inn: "Cefditoren"
predicted_indications: ["rheumatoid arthritis"]
last_modified_at: 2026-11-24
description: "Cefditoren：預測新適應症為類風濕性關節炎 (Rheumatoid Arthritis)（證據等級 L5）。原適應症：許可證資料未載明"
---

# Cefditoren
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

## Cefditoren：從未載明的原適應症到類風濕性關節炎
{: .text-alpha }

## 一句話總結

Cefditoren 是第三代口服頭孢菌素類抗生素（以 pivoxil 前驅藥形式給藥），香港許可證資料中未載明其核准適應症。
TxGNN 模型預測它可能對**類風濕性關節炎 (Rheumatoid Arthritis)** 有效，但目前**沒有任何臨床試驗或文獻**支持這個方向，僅為模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 許可證資料未載明 |
| 預測新適應症 | 類風濕性關節炎 (Rheumatoid Arthritis) |
| TxGNN 預測分數 | 0.9902 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。根據已知資訊，Cefditoren 是第三代口服頭孢菌素，透過結合青黴素結合蛋白 (PBP) 來抑制細菌細胞壁合成，用於抗菌治療。

這種作用機轉與類風濕性關節炎（一種自體免疫性發炎疾病）之間**沒有已知的機轉關聯**。Cefditoren 並無已知與類風濕性關節炎相關的免疫調節或抗發炎活性。

TxGNN 模型（深度學習）給出的高分（0.9902）可能反映模型在相關疾病之間學到的相似性，並非生物學證據。任何進一步的推測（例如腸道菌叢調節、抗生素對感染誘發自體免疫的影響）都缺乏現有資料支持。

此外，pivoxil 基團會釋出 pivalate，可能造成肉鹼 (carnitine) 耗竭，這是需要留意的安全性疑慮，而非益處。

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
| HK-59773 | MEIACT TAB 200MG | 單一成分 | MEDREICH FAR EAST LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-cefditoren-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Cefditoren 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | cefditoren (as pivoxil) | 1 |
| 註冊證持有商 | MEDREICH FAR EAST LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-cefditoren-1 -->

## 安全性考量

- **藥物交互作用**：共查得 27 筆交互作用，以下為資料中列出的主要項目，均為中度等級：
  - 抑酸劑與制酸劑：Aluminum hydroxide、Calcium carbonate、Magnesium carbonate、Magnesium hydroxide、Magnesium oxide、Magaldrate、Sodium bicarbonate、Sodium citrate
  - H2 受體拮抗劑：Famotidine、Ranitidine、Cimetidine、Nizatidine、Ranitidine (bismuth citrate)
  - 質子幫浦抑制劑：Omeprazole、Esomeprazole、Lansoprazole、Dexlansoprazole、Rabeprazole、Pantoprazole
  - 抗凝血劑：Dicoumarol
- **其他考量**：pivoxil 前驅藥釋出的 pivalate 可能導致肉鹼耗竭。

其餘警語與禁忌症資料請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測來自 TxGNN 模型（深度學習），可能反映模型在相關疾病之間學到的相似性，沒有臨床試驗、文獻或明確的機轉支持，證據等級為 L5。
- 抗菌機轉與類風濕性關節炎的免疫發炎病理缺乏關聯，且 pivalate 相關的肉鹼耗竭風險使風險效益不明。

**若要推進需要：**
- 建立合理的機轉假說，並以前臨床研究驗證（例如在關節炎模型中的免疫或抗發炎活性）
- 取得詳細的作用機轉資料（MOA）
- 取得香港仿單中的警語、禁忌症與核准適應症
- 文獻與臨床試驗的系統性檢索，確認是否有任何與類風濕性關節炎直接相關的研究

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

