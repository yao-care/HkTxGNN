---
layout: default
title: Cefazolin
parent: 僅模型預測 (L5)
nav_order: 169
evidence_level: L5
indication_count: 8
monitor_inn: "CEFAZOLIN"
predicted_indications: ["infectious otitis media", "bronchitis", "middle ear disease", "chronic otitis media", "suppurative otitis media", "otosalpingitis", "non-suppurative otitis media", "allergic otitis media"]
last_modified_at: 2026-11-24
description: "Cefazolin：預測新適應症為感染性中耳炎 (infectious otitis media)（證據等級 L5）。香港藥劑製品註冊：3 張（有效 3 張）"
---

# Cefazolin
{: .fs-9 }

證據等級: **L5** | 預測適應症: **8** 個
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

## Cefazolin：第一代頭孢菌素（抑制細菌細胞壁合成）→ 感染性中耳炎 (infectious otitis media)
{: .text-alpha }

## 一句話總結

Cefazolin 是第一代頭孢菌素類抗生素，已在香港取得單一成分注射劑許可證。
TxGNN 模型預測它可能對**感染性中耳炎 (infectious otitis media)** 有效，
但目前**沒有臨床試驗**，且沒有直接研究 cefazolin 治療此疾病的文獻，證據主要來自模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 感染性中耳炎 (infectious otitis media) |
| TxGNN 預測分數 | 0.9944 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Cefazolin 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Cefazolin 是一種抗菌藥物。[…] Cefazolin 是一種殺菌劑，藉由抑制細菌細胞壁合成而發揮作用。」英文原文："Cefazolin is an antibacterial drug. […] Cefazolin is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis."（[DailyMed: Cefazolin (cefazolin sodium) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d91a8d13-99a0-4d87-88dc-71cbd37922b4)，版本日期 2026-08-31；查閱日期 2026-11-19）。根據已知資訊，cefazolin 是第一代頭孢菌素，作用方式是結合青黴素結合蛋白（PBP），抑制細菌細胞壁合成。它對鏈球菌及對甲氧西林敏感的金黃色葡萄球菌（MSSA）等革蘭氏陽性菌有活性，而這些細菌可引起中耳炎。

不過，cefazolin 對流感嗜血桿菌和卡他莫拉菌的覆蓋有限，且中耳炎的常規治療並不以注射給藥為主。因此機轉上只是部分合理，並非明確的首選。

現有文獻中，2025 年的 Gradenigo 症候群病例（中耳炎的併發症）是以 ceftazidime 加 cefazolin 合併經驗性治療，無法分辨 cefazolin 單獨的貢獻。另一篇為 1986 年 Stevens-Johnson 症候群的回顧，內容與 cefazolin 治療中耳炎無直接關係。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [39567876](https://pubmed.ncbi.nlm.nih.gov/39567876/) | 2025 | 病例報告/系列 | Ann Otol Rhinol Laryngol | 兒童 Gradenigo 症候群（中耳炎併發症）使用 ceftazidime 加 cefazolin 經驗性治療，無法單獨評估 cefazolin 的作用 |
| [3742953](https://pubmed.ncbi.nlm.nih.gov/3742953/) | 1986 | Review | Clin Pharm | Stevens-Johnson 症候群的處置回顧；病例曾因中耳炎使用抗生素，與 cefazolin 療效無直接關聯 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-64519 | STAZOLIN POWDER FOR SOLUTION FOR INJECTION 1G | 單一成分 | KAI YUEN PHARMACEUTICAL CO | 有效 |
| HK-34125 | CEFAZOLIN FOR INJ 1G (YUNG SHIN) | 單一成分 | YUNG SHIN CO LTD | 有效 |
| HK-47264 | CEFAZOLIN SODIUM FOR INJ 1G | 單一成分 | THE UNITED LABORATORIES LTD | 有效 |

<!-- licenses:end -->

## 安全性考量

- **藥物交互作用**：共查得 100 筆交互作用紀錄，中等程度的包括 Kanamycin、Neomycin、Streptomycin（皆為胺基糖苷類）及 Picosulfuric acid。其餘如 Amphotericin B、Mannitol、Acetylsalicylic acid、Metformin 等分級為未知。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗，也沒有直接研究 cefazolin 治療感染性中耳炎的文獻，證據僅有模型預測，故為 L5。
- 機轉上對流感嗜血桿菌等常見致病菌的覆蓋有限，且注射給藥並非中耳炎的標準途徑。

**若要推進需要：**
- 取得完整作用機轉資料，並釐清 cefazolin 對中耳炎常見致病菌的覆蓋範圍
- 取得香港仿單中的警語、禁忌症與核准適應症資料
- 進行文獻回顧或設計比較性臨床研究，直接評估 cefazolin 對感染性中耳炎的療效
- 評估給藥途徑（注射）與中耳炎臨床使用情境的相容性

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Cefazolin (cefazolin sodium) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d91a8d13-99a0-4d87-88dc-71cbd37922b4) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

