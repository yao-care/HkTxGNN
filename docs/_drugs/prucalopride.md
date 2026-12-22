---
layout: default
title: Prucalopride
parent: 僅模型預測 (L5)
nav_order: 885
evidence_level: L5
indication_count: 10
drugbank_id: DB06480
monitor_inn: "Prucalopride"
predicted_indications: ["hypoalphalipoproteinemia", "homozygous familial hypercholesterolemia", "duodenal ulcer (disease)", "oral candidiasis", "obsolete familial combined hyperlipidemia", "amyloidosis (disease)", "strongyloidiasis", "HIV infectious disease", "primary amyloidosis", "acquired amyloid peripheral neuropathy"]
last_modified_at: 2026-12-23
description: "Prucalopride：預測新適應症為低 α 脂蛋白血症 (hypoalphalipoproteinemia)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Prucalopride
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

## Prucalopride: 低 α 脂蛋白血症 (hypoalphalipoproteinemia)
{: .text-alpha }

## 一句話總結

Prucalopride 是一種促腸道動力藥，在香港已有上市許可證。
TxGNN 模型預測它可能對**低 α 脂蛋白血症 (hypoalphalipoproteinemia)** 有效（預測分數 0.9982），
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅屬模型的計算預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 低 α 脂蛋白血症 (hypoalphalipoproteinemia) |
| TxGNN 預測分數 | 0.9982 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Prucalopride 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Prucalopride 為一種選擇性血清素第 4 型（5-HT 4 ）受體促效劑，屬胃腸道（GI）促動力藥，可刺激結腸蠕動（高振幅推進性收縮 [HAPCs]），從而增加腸道蠕動。在體外試驗中，於濃度超過 5-HT 4 受體親和力 150 倍或以上時，prucalopride 並未產生經由 5-HT 2A、5-HT 2B、5-HT 3、胃動素（motilin）或 CCK-A 受體所介導的作用。」英文原文："Prucalopride, a selective serotonin type 4 (5-HT 4 ) receptor agonist, is a gastrointestinal (GI) prokinetic agent that stimulates colonic peristalsis (high-amplitude propagating contractions [HAPCs]), which increases bowel motility. Prucalopride was devoid of effects mediated via 5-HT 2A, 5-HT 2B, 5-HT 3, motilin or CCK-A receptors in vitro at concentrations exceeding 5-HT 4 receptor affinity by 150-fold or greater."（[DailyMed: Motegrity (prucalopride) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bca1e4c6-4b2b-4876-8ab3-654629c4ff1b)，版本日期 2025-07-17；查閱日期 2026-11-19）。已知 Prucalopride 屬於選擇性 5-HT4 受體促效劑，主要作用是促進腸道蠕動。

從現有資料看，5-HT4 促效作用與高密度脂蛋白（HDL）代謝之間，並無已建立的機轉關聯。這個預測目前只是模型的計算結果，缺乏生物學上的支持，不應僅憑高分就推進開發。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-61189 | RESOLOR TABLETS 1MG | 單一成分 | AMDIPHARM MERCURY (HONG KONG) LIMITED | 有效 |

<!-- licenses:end -->

## 安全性考量

- **藥物交互作用**：本次彙整的資料共記錄 98 項交互作用，主要例子如下：
  - 中度：Aclidinium、Levonorgestrel、Norethisterone、Hyoscyamine、Ethinylestradiol、Atropine、Benzatropine、Biperiden、Glycopyrronium、Clidinium
  - 輕度：Nifedipine、Afatinib、Alpelisib、Amiodarone、Cobicistat、Captopril、Diltiazem、Spironolactone、Carvedilol、Conivaptan

其餘警語與禁忌症資料請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 這項預測只有模型分數，沒有臨床試驗或文獻，且 5-HT4 促效作用與 HDL 代謝之間沒有已知的機轉連結，證據等級為 L5。

**若要推進需要：**
- 補充 Prucalopride 完整的作用機轉資料，釐清是否可能影響脂質代謝
- 進行系統性文獻檢索與前臨床研究，驗證與低 α 脂蛋白血症的關聯
- 取得香港原廠仿單的警語與禁忌症資料，供安全性評估使用

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Motegrity (prucalopride) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bca1e4c6-4b2b-4876-8ab3-654629c4ff1b) |
| 2026-12-01 | 「狀態為有效（單一成分）。…」→「單一成分製劑（狀態見上表）。…」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

