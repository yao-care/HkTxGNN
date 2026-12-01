---
layout: default
title: Alirocumab
parent: 僅模型預測 (L5)
nav_order: 37
evidence_level: L5
indication_count: 10
monitor_inn: "Alirocumab"
predicted_indications: ["ichthyosis, X-linked, without steroid sulfatase deficiency", "disorder of other vitamins and cofactors metabolism and transport", "xanthomatosis (disease)", "46,XY disorder of sexual development due to dihydrotestosterone backdoor pathway biosynthesis defect", "cholesterol catabolic process disease", "46,XY disorder of sex development due to a cholesterol synthesis defect", "dappled diaphyseal dysplasia", "neutral lipid storage disease", "3-hydroxyacyl-CoA dehydrogenase deficiency", "spastic paraplegia-optic atrophy-neuropathy and spastic paraplegia-optic atrophy-neuropathy-related disorder"]
last_modified_at: 2026-11-24
description: "Alirocumab：預測新適應症為魚鱗癬，X 連鎖，無類固醇硫酸酯酶缺乏 (ichthyosis, X-linked, without steroid sulfatase deficiency)（證據等級 L5）。香港藥劑製品註冊：3 張（有效 3 張）"
---

# Alirocumab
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

## Alirocumab：PCSK9 單株抗體 → 魚鱗癬，X 連鎖，無類固醇硫酸酯酶缺乏 (ichthyosis, X-linked, without steroid sulfatase deficiency)
{: .text-alpha }

## 一句話總結

Alirocumab 是一種針對 PCSK9 的單株抗體，透過增加低密度脂蛋白受體（LDLR）的回收來降低 LDL 膽固醇。
TxGNN 模型預測它可能對**魚鱗癬，X 連鎖，無類固醇硫酸酯酶缺乏 (ichthyosis, X-linked, without steroid sulfatase deficiency)** 有效，
但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 魚鱗癬，X 連鎖，無類固醇硫酸酯酶缺乏 (ichthyosis, X-linked, without steroid sulfatase deficiency) |
| TxGNN 預測分數 | 0.9943 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Alirocumab 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Alirocumab為一種人類單株抗體，可與前蛋白轉化酶枯草桿菌蛋白酶/kexin第9型（PCSK9）結合。PCSK9會與肝細胞表面的低密度脂蛋白（LDL）受體（LDLR）結合，以促進LDLR於肝臟內降解。」英文原文："Alirocumab is a human monoclonal antibody that binds to proprotein convertase subtilisin kexin type 9 (PCSK9). PCSK9 binds to the low-density lipoprotein (LDL) receptors (LDLR) on the surface of hepatocytes to promote LDLR degradation within the liver."（[DailyMed: Praluent (alirocumab) prescribing information, Regeneron Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7bcfbac2-e8ac-4569-8edc-bcde3b1fd172)，版本日期 2026-07-16；查閱日期 2026-11-19）。根據已知資訊，Alirocumab 是 PCSK9 中和型單株抗體，藉由阻斷 PCSK9 與 LDLR 的結合，提高肝臟 LDLR 數量，進而降低血中 LDL 膽固醇。

X 連鎖魚鱗癬與膽固醇硫酸酯的累積有關，因此在膽固醇代謝上可以想像一個鬆散的關聯。然而，Alirocumab 的作用在於降低循環中的 LDL 膽固醇，並沒有證據顯示它能直接改善皮膚屏障疾病，也無法處理膽固醇硫酸酯累積的根本原因。

整體而言，這個預測的機轉支持相當薄弱，應視為待驗證的假說，而非有依據的新用途。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-67571 | PRALUENT SOLUTION FOR INJECTION IN PRE-FILLED PEN 300MG/2ML | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |
| HK-64761 | PRALUENT SOLUTION FOR INJECTION IN PREFILLED PEN 150MG/ML | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |
| HK-64762 | PRALUENT SOLUTION FOR INJECTION IN PREFILLED PEN 75MG/ML | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

## 安全性考量

- **藥物交互作用**：本次彙整的資料中僅有藥理層面的標靶紀錄（標靶為 PCSK9），沒有具體的藥物間交互作用分級資料。

其餘安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測僅來自模型分數，沒有任何臨床試驗或文獻直接研究這個疾病，證據等級為 L5。
- Alirocumab 的作用機轉（降低 LDL 膽固醇）與 X 連鎖魚鱗癬的病理（膽固醇硫酸酯累積、皮膚屏障異常）之間缺乏明確的機轉連結。

**若要推進需要：**
- 釐清 PCSK9 抑制與皮膚膽固醇硫酸酯代謝之間是否存在可驗證的機轉連結
- 以細胞或動物模型進行前臨床研究
- 取得原廠仿單的警語與禁忌症資料，完成安全性評估
- 補充詳細的作用機轉資料

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Praluent (alirocumab) prescribing information, Regeneron Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7bcfbac2-e8ac-4569-8edc-bcde3b1fd172) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

