---
layout: default
title: Acyclovir
parent: 僅模型預測 (L5)
nav_order: 23
evidence_level: L5
indication_count: 10
monitor_inn: "acyclovir"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "common wart", "post-infectious neuralgia", "hepatitis C induced liver cirrhosis", "eosinophilic pustular folliculitis", "sequela of COVID-19", "vulvovaginal candidiasis", "papular urticaria", "disease of orbital region", "epidemic keratoconjunctivitis"]
last_modified_at: 2026-12-15
description: "Acyclovir：預測新適應症為點狀上皮角膜結膜炎 (punctate epithelial keratoconjunctivitis)（證據等級 L5）。香港藥劑製品註冊：130 張（有效 127 張）"
---

# Acyclovir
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

## Acyclovir：核苷類抗病毒藥物 → 點狀上皮角膜結膜炎 (punctate epithelial keratoconjunctivitis)
{: .text-alpha }

## 一句話總結

Acyclovir 是一種核苷類抗病毒藥物，在香港已有多張許可證。
TxGNN 模型預測它可能對**點狀上皮角膜結膜炎 (punctate epithelial keratoconjunctivitis)** 有效，
但目前**沒有臨床試驗**，僅有 2 篇與此疾病並不直接相關的文獻，證據相當薄弱。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 點狀上皮角膜結膜炎 (punctate epithelial keratoconjunctivitis) |
| TxGNN 預測分數 | 0.9967 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 127 張／共 130 張） |
| 許可證數 | 130 張（有效 127 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

Acyclovir 被病毒的胸苷激酶活化後，會抑制皰疹病毒的 DNA 聚合酶。根據美國 FDA 核准的 Acyclovir 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Acyclovir 是一種合成嘌呤核苷類似物，在體外及體內對第 1 型單純疱疹病毒（HSV-1）、第 2 型單純疱疹病毒（HSV-2）及水痘帶狀疱疹病毒（VZV）具有抑制活性。由於 acyclovir 對 HSV 及 VZV 所編碼的胸苷激酶（TK）具有親和力，其抑制活性具有高度選擇性。」英文原文："Acyclovir is a synthetic purine nucleoside analogue with in vitro and in vivo inhibitory activity against herpes simplex virus types 1 (HSV-1), 2 (HSV-2), and varicella-zoster virus (VZV). The inhibitory activity of acyclovir is highly selective due to its affinity for the enzyme thymidine kinase (TK) encoded by HSV and VZV."（[DailyMed: acyclovir prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=499c6a98-0614-4ded-8526-909942bae8a4)，版本日期 2026-06-26；查閱日期 2026-11-19）。

點狀上皮角膜炎可由單純皰疹病毒 (HSV) 或水痘帶狀皰疹病毒 (VZV) 引起，因此在抗病毒機轉上有合理的連結。

不過，目前取得的 2 篇文獻分別探討微孢子蟲角膜結膜炎與愛滋病患者的角膜脂質沉積，這兩者都不是 acyclovir 有效的疾病。因此這個預測目前僅是模型推論，尚無臨床證據支持。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [21934222](https://pubmed.ncbi.nlm.nih.gov/21934222/) | 2011 | 病例系列 | Indian J Pathol Microbiol | 描述東印度族群微孢子蟲角膜結膜炎的特徵，與 acyclovir 無直接關聯 |
| [7825685](https://pubmed.ncbi.nlm.nih.gov/7825685/) | 1995 | 病例系列 | Am J Ophthalmol | 兩名愛滋病患者因藥物引起角膜脂質沉積，與本預測無直接關聯 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-30325 | ZOVIRAX TAB 400MG | 單一成分 | GLAXOSMITHKLINE LIMITED | 有效 |
| HK-54026 | HERAX 400 TAB 400MG | 單一成分 | HANG LUNG TRADING (H.K.) CO | 有效 |
| HK-41261 | ACYCLOVIR 800 STADA TAB | 單一成分 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |
| HK-58833 | GYNOVIR CREAM 5% | 單一成分 | GAILY PHARMACEUTICAL COMPANY LIMITED | 有效 |
| HK-66909 | ACYCLOVIR STELLA TABLETS 200MG | 單一成分 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |

上表列出其中 5 張（共 130 張）。

<!-- licenses:end -->

香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。

<!-- review:begin hk-lic-20261117-acyclovir-1 -->

> **查核更正（2026-11-24）**：原文為「本藥目前有效的許可證至少 20 張，清單可能不完整。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證皆為單一成分，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-acyclovir-1 -->

<!-- review:begin hk-lf-20261225-acyclovir-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Acyclovir 在資料中有 130 項註冊，其中 127 項仍在現行名單，3 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | aciclovir | 127 |
| 註冊證持有商 | HONG KONG MEDICAL SUPPLIES LTD | 9 |
| 註冊證持有商 | EUROPHARM LAB CO LTD | 8 |
| 註冊證持有商 | WELLDONE PHARMACEUTICALS LIMITED | 8 |
| 註冊證持有商 | WILSON TRADING COMPANY LIMITED | 7 |
| 註冊證持有商 | UNICORN LABORATORIES O/B AMERICAN UNICORN LABORATORIES LIMITED | 7 |
| 註冊證持有商 | 其餘 42 項 | 88 |
| 製劑類別 | 單一成分 | 127 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 127 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-acyclovir-1 -->

## 安全性考量

- **藥物交互作用**：已查得 454 筆交互作用紀錄，其中中度者包括 Balsalazide、Mesalazine、Olsalazine、Sulfasalazine、Trospium。其餘多數等級未明。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測只有模型分數支持，沒有直接研究此疾病的臨床試驗或文獻，證據等級為 L5。
- 雖然抗病毒機轉上有合理性（HSV/VZV 所致者），但取得的文獻與 acyclovir 療效無關。

**若要推進需要：**
- 搜尋 acyclovir 用於 HSV/VZV 相關點狀上皮角膜炎的臨床研究
- 釐清此疾病的病因分型，確認哪些亞型適用抗皰疹病毒藥物
- 取得詳細作用機轉資料與眼用劑型（如眼用凝膠或軟膏）的可行性評估
- 取得原廠仿單的警語與禁忌症資料，完成安全性審查

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「本藥目前有效的許可證至少 20 張，清單可能不完整。」→「香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: acyclovir prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=499c6a98-0614-4ded-8526-909942bae8a4) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 127 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

