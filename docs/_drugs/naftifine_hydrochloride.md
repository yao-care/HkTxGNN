---
layout: default
title: Naftifine Hydrochloride
parent: 僅模型預測 (L5)
nav_order: 715
evidence_level: L5
indication_count: 3
drugbank_id: DB00735
monitor_inn: "Naftifine"
predicted_indications: ["ectothrix infectious disease", "pityriasis versicolor", "endothrix infectious disease"]
last_modified_at: 2026-12-23
description: "Naftifine Hydrochloride：預測新適應症為外毛癬菌型感染症 (ectothrix infectious disease)（證據等級 L5）。香港藥劑製品註冊：10 張（有效 10 張）"
---

# Naftifine Hydrochloride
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

## Naftifine Hydrochloride: 外毛癬菌型感染症 (ectothrix infectious disease)
{: .text-alpha }

## 一句話總結

Naftifine Hydrochloride 是一種外用烯丙胺類（allylamine）抗黴菌藥，在香港以乳膏劑型上市。
TxGNN 模型預測它可能對**外毛癬菌型感染症 (ectothrix infectious disease)** 有效，
但目前**沒有臨床試驗和文獻**直接支持這個方向，僅屬模型預測階段。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 外毛癬菌型感染症 (ectothrix infectious disease) |
| TxGNN 預測分數 | 0.9969 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 10 張／共 10 張） |
| 許可證數 | 10 張（有效 10 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Naftifine Hydrochloride 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「NAFTIN ® Gel 為一種外用抗真菌藥物。[…] Naftifine 為一種屬於丙烯胺類的抗真菌劑。雖然其對真菌的確切作用機轉尚未明瞭，但 naftifine hydrochloride 似乎係透過抑制角鯊烯 2, 3-環氧酶而干擾固醇的生物合成。」英文原文："NAFTIN ® Gel is a topical antifungal drug. […] Naftifine is an antifungal that belongs to the allylamine class. Although the exact mechanism of action against fungi is not known, naftifine hydrochloride appears to interfere with sterol biosynthesis by inhibiting the enzyme squalene 2, 3-epoxidase."（[DailyMed: Naftin (naftifine hydrochloride) prescribing information, Legacy Pharma USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6c6ee055-4031-45a7-8561-ccd989343580)，版本日期 2025-07-30；查閱日期 2026-12-22）。根據已知的藥理特性，Naftifine 屬於烯丙胺類，可抑制角鯊烯環氧酶（squalene epoxidase），阻斷麥角固醇（ergosterol）合成，對皮癬菌（dermatophytes）有活性。

外毛癬菌型感染是皮癬菌侵犯毛髮表面（毛幹外側）的感染型態，常見於頭癬。因此從抗黴菌標的來看，這個預測在機轉上有其合理性。

不過有一個明顯限制：外用藥物預期無法在毛囊內達到足夠濃度，而頭癬等毛髮感染的標準治療是全身性抗黴菌藥物。因此這個預測在實際給藥上存在挑戰，需要審慎看待。

## 臨床試驗證據

目前無針對外毛癬菌型感染症的相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-53383 | EXODERIL CREAM 1%W/W | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-59698 | SYUCIDAL CREAM 1% | 單一成分 | WELLDONE PHARMACEUTICALS LIMITED | 有效 |
| HK-59699 | PLAMIDERM CREAM 1% | 單一成分 | WELLDONE PHARMACEUTICALS LIMITED | 有效 |
| HK-59700 | LONADERM CREAM 1% | 單一成分 | WELLDONE PHARMACEUTICALS LIMITED | 有效 |
| HK-59701 | NACOSIL CREAM 1% | 單一成分 | WELLDONE PHARMACEUTICALS LIMITED | 有效 |

上表列出其中 5 張（共 10 張）。

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
目前僅有模型預測分數，沒有直接針對此疾病的臨床試驗或文獻，證據等級為 L5。此外，外用劑型難以進入毛囊與毛幹，而這類感染的標準治療為全身性抗黴菌藥，因此暫不建議推進。

**若要推進需要：**
- 取得詳細的作用機轉資料（MOA）
- 評估外用 Naftifine 在毛囊／毛幹的藥物滲透與濃度
- 取得香港仿單的警語與禁忌資料，完成安全性篩選
- 先進行體外或小規模探索性研究，確認對毛髮感染相關皮癬菌的實際療效

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Naftin (naftifine hydrochloride) prescribing information, Legacy Pharma USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6c6ee055-4031-45a7-8561-ccd989343580) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Naftin (naftifine hydrochloride) prescribing information, Legacy Pharma USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6c6ee055-4031-45a7-8561-ccd989343580) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

