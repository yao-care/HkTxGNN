---
layout: default
title: Cefpodoxime
parent: 僅模型預測 (L5)
nav_order: 172
evidence_level: L5
indication_count: 2
monitor_inn: "Cefpodoxime"
predicted_indications: ["osteoarthritis", "rheumatoid arthritis"]
last_modified_at: 2026-11-24
description: "Cefpodoxime：預測新適應症為骨關節炎 (Osteoarthritis)（證據等級 L5）。原適應症：目前許可證資料未載明核准適應症"
---

# Cefpodoxime
{: .fs-9 }

證據等級: **L5** | 預測適應症: **2** 個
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

## Cefpodoxime：從細菌感染到骨關節炎
{: .text-alpha }

## 一句話總結

Cefpodoxime 是第三代口服頭孢菌素類抗生素，已在香港取得許可證。
TxGNN 模型預測它可能對**骨關節炎 (Osteoarthritis)** 有效（另預測類風濕性關節炎），
但目前**沒有任何臨床試驗或文獻**支持，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 目前許可證資料未載明核准適應症 |
| 預測新適應症 | 骨關節炎 (Osteoarthritis) |
| TxGNN 預測分數 | 0.9925 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Cefpodoxime 作用機轉（非官方翻譯）：「細菌青黴素結合蛋白抑制劑」。英文原文："Bacterial penicillin-binding protein inhibitor"（[ChEMBL CHEMBL1672 (cefpodoxime): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1672)，CC BY-SA 3.0；查閱日期 2026-11-19）。根據已知資訊，Cefpodoxime 是第三代口服頭孢菌素，一般認為透過結合青黴素結合蛋白（PBP）抑制細菌細胞壁合成，用於細菌感染。

骨關節炎主要是退化性、非感染性疾病，與抗菌機轉缺乏明確關聯。Cefpodoxime 並無已知的抗發炎、軟骨保護或止痛作用。此高分來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據。

第二個預測適應症為**類風濕性關節炎**（分數 0.9924）。同樣缺乏證據：Cefpodoxime 不作用於 TNF、IL-6、JAK/STAT 或 B/T 細胞訊號等自體免疫路徑。需注意，化膿性關節炎是不同的疾病，不應與類風濕性關節炎混為一談。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-64662 | CACEF 100 DISPERSIBLE TABLETS 100MG | 單一成分 | JULIUS CHEN & COMPANY (HK) LIMITED | 有效 |
| HK-59185 | CP 200 TAB 200MG | 單一成分 | DELTAPHARM LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-cefpodoxime-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Cefpodoxime 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | cefpodoxime (as proxetil) | 2 |
| 註冊證持有商 | JULIUS CHEN & COMPANY (HK) LIMITED | 1 |
| 註冊證持有商 | DELTAPHARM LIMITED | 1 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-cefpodoxime-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共記錄 78 項交互作用，以下為部分中度等級項目：
  - 抑酸劑與制酸劑：Famotidine、Ranitidine、Cimetidine、Nizatidine、Aluminum hydroxide、Calcium carbonate、Magaldrate、Magnesium carbonate、Magnesium hydroxide、Magnesium oxide
  - 氫離子幫浦抑制劑：Omeprazole、Esomeprazole、Lansoprazole、Dexlansoprazole、Rabeprazole、Pantoprazole
  - 其他：Balsalazide、Kanamycin、Neomycin

警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
兩個預測適應症（骨關節炎、類風濕性關節炎）都只有模型分數，沒有臨床試驗或文獻佐證，機轉上也缺乏合理連結，證據等級為 L5。

**若要推進需要：**
- 取得 Cefpodoxime 的作用機轉資料，並評估與關節疾病的生物學關聯
- 系統性檢索是否有針對骨關節炎或類風濕性關節炎的前臨床或臨床研究
- 取得香港衛生署核准的仿單，確認適應症、警語與禁忌症
- 若有機轉假說支持，再設計前臨床驗證，之後才考慮臨床試驗

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL1672 (cefpodoxime): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1672) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

