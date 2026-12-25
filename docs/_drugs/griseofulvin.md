---
layout: default
title: Griseofulvin
parent: 僅模型預測 (L5)
nav_order: 428
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Griseofulvin：預測新適應症為蠅蛆症 (Myiasis)（證據等級 L5）。原適應症：足癬、體癬、甲癬、癬類感染、鼠蹊與肛周皮癬菌病、鬚癬、頭皮或鬚部皮癬菌病"
monitor_inn: "GRISEOFULVIN"
predicted_indications: ["myiasis", "wound myiasis", "furuncular myiasis", "creeping myiasis", "echinococcus granulosus infectious disease"]
---

# Griseofulvin
{: .fs-9 }

證據等級: **L5** | 預測適應症: **5** 個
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

## Griseofulvin：從皮癬菌感染（癬類）到蠅蛆症
{: .text-alpha }

## 一句話總結

Griseofulvin 是一種抗黴菌藥物，原本用於治療足癬、體癬、甲癬、頭皮與鬚部皮癬菌感染等皮膚癬菌病。
TxGNN 模型預測它可能對**蠅蛆症 (Myiasis)** 有效，但目前**沒有任何臨床試驗或文獻**支持這個方向，僅屬模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 足癬、體癬、甲癬、癬類感染、鼠蹊與肛周皮癬菌病、鬚癬、頭皮或鬚部皮癬菌病 |
| 預測新適應症 | 蠅蛆症 (Myiasis) |
| TxGNN 預測分數 | 0.9941 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 9 張／共 9 張） |
| 許可證數 | 9 張（有效 9 張） |
| 建議決策 | Hold |

註：香港許可證資料中未提供核准適應症文字。

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Griseofulvin 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Griseofulvin 的作用機轉為與有絲分裂所需的微管蛋白結合。[…] Griseofulvin 的作用機轉為與有絲分裂所需的微管蛋白結合。體內活性 如「適應症與用法」章節所述，griseofulvin 可能對下列皮癬菌的大多數菌株具有活性：Epidermophyton floccosum、Microsporum audouinii、Microsporum canis、Microsporum gypseum、Trichophyton crateriformis、Trichophyton gallinae、Trichophyton interdigitalis、Trichophyton megnini、Trichophyton mentagrophytes、Trichophyton rubrum、Trichophyton sulphureum、Trichophyton schoenleini、Trichophyton tonsurans 及 Trichophyton verrucosum。」英文原文："The mechanism of griseofulvin consists of binding microtubular proteins, which are required for mitosis. […] The mechanism of griseofulvin consists of binding microtubular proteins, which are required for mitosis. Activity In Vivo Griseofulvin may be active against most strains of the following dermatophytes as described in the INDICATIONS AND USAGE section: Epidermophyton floccosum, Microsporum audouinii, Microsporum canis, Microsporum gypseum, Trichophyton crateriformis, Trichophyton gallinae, Trichophyton interdigitalis, Trichophyton megnini, Trichophyton mentagrophytes, Trichophyton rubrum, Trichophyton sulphureum, Trichophyton schoenleini, Trichophyton tonsurans and Trichophyton verrucosum."（[DailyMed: griseofulvin prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=98829d90-b289-4bec-a625-7af412a5cb2d)，版本日期 2025-05-14；查閱日期 2026-11-19）。一般已知 Griseofulvin 是抗黴菌藥物，會結合微管蛋白 (tubulin)，干擾黴菌的微管功能與有絲分裂。

蠅蛆症是雙翅目蒼蠅幼蟲造成的寄生蟲感染，與皮膚癬菌病的病原體完全不同。目前**沒有已知的機轉依據**，可說明靠微管蛋白為標的的作用能在臨床可達劑量下影響幼蟲發育。0.9941 的高分僅是 TxGNN 模型（深度學習）的預測分數，可能反映模型從相關疾病之間學到的相似性，並非生物學證據。

另外，蠅蛆症的標準治療（移除幼蟲、ivermectin）本來就有效，未滿足的醫療需求低。

同樣被預測的還有其他蠅蛆症亞型：癤性蠅蛆症 (furuncular myiasis)、傷口蠅蛆症 (wound myiasis)、遊走性蠅蛆症 (creeping myiasis)，三者分數皆為 0.9934，且完全相同。這顯示預測很可能是從上層疾病節點傳遞而來，並非各自獨立的證據。

排名第 5 的**細粒棘球絨蟲感染 (Echinococcus granulosus，分數 0.9932)** 有一點概念上的類比：治療該病的 benzimidazole 類藥物（albendazole、mebendazole）同樣作用於微管蛋白。但 Griseofulvin 並無證據顯示能結合該寄生蟲的 β-tubulin，同樣沒有前臨床資料，因此仍屬推測。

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
| HK-34137 | GRISEOFULVIN TAB 125MG (VICKMANS) | 單一成分 | VICKMANS LABORATORIES LTD | 有效 |
| HK-33380 | GRISEOFULVIN TAB 500MG | 單一成分 | APT PHARMA LIMITED | 有效 |
| HK-26326 | FUYOU TAB 500MG | 單一成分 | WILCOME PHARMACEUTICAL CO LTD | 有效 |
| HK-66191 | NACOSIL GRISEOFULVIN TABLETS 250MG | 單一成分 | WELLDONE PHARMACEUTICALS LIMITED | 有效 |
| HK-31024 | MEDOFULVIN 125 TAB 125MG | 單一成分 | STAR MEDICAL SUPPLIES LTD | 有效 |

上表列出其中 5 張（共 9 張）。

<!-- licenses:end -->

香港含本藥成分的許可證皆為單方製劑，張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表。此處僅列出 5 張主要許可證。

<!-- review:begin hk-lic-20261201s-griseofulvin-1 -->

> **查核更正（2026-12-01）**：原文為「香港共有 9 張有效單方許可證，皆為上市中，無已註銷者。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-griseofulvin-1 -->

---

<!-- review:begin hk-lf-20261225-griseofulvin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Griseofulvin 在資料中有 9 項註冊，其中 9 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | griseofulvin | 9 |
| 註冊證持有商 | STAR MEDICAL SUPPLIES LTD | 2 |
| 註冊證持有商 | CHRISTO PHARM LTD | 2 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 1 |
| 註冊證持有商 | APT PHARMA LIMITED | 1 |
| 註冊證持有商 | WILCOME PHARMACEUTICAL CO LTD | 1 |
| 註冊證持有商 | 其餘 2 項 | 2 |
| 製劑類別 | 單一成分 | 9 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 9 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-griseofulvin-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自 TxGNN 知識圖譜的藥物－疾病禁忌關聯，並非仿單內容）：
  - 肝衰竭
  - 紫質症（含遺傳性紫質症、紫質代謝疾病）
  - 系統性紅斑狼瘡（含兒童型）
  - 物質濫用／依賴
  - 顆粒球缺乏症與各類嗜中性白血球低下症（含先天性、週期性、體質性嗜中性白血球低下等）
- **藥物交互作用**：資料庫共查得 100 筆，其中中度交互作用包括：
  - 抗凝血劑與抗血小板藥：Warfarin、Apixaban、Rivaroxaban、Ticagrelor、Dicoumarol
  - 降血糖藥：Saxagliptin、Linagliptin、Repaglinide
  - 止吐藥與其他：Aprepitant、Rolapitant、Naloxegol、Eliglustat、Nitisinone
  - 抗瘧與驅蟲藥：Artemether、Mefloquine、Praziquantel

  輕度者如 Acetylsalicylic acid、Liraglutide。

香港仿單的警語與禁忌資料尚未取得，詳細安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測證據等級僅為 L5，無任何臨床試驗或文獻，且沒有合理的機轉連結。多個蠅蛆症亞型的分數完全相同，顯示預測來自疾病本體的傳遞效應。
- 現有標準治療（移除幼蟲、ivermectin）已有效，新增用途的需求低。

**若要推進需要：**
- 取得 Griseofulvin 的作用機轉資料
- 取得香港仿單的警語與禁忌資料，完成安全性篩選
- 若仍想探索，應先做體外試驗（如對幼蟲或棘球絨蟲原頭節的活性測試），再考慮後續研究
- 確認給藥途徑的相容性（目前尚待評估）

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: griseofulvin prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=98829d90-b289-4bec-a625-7af412a5cb2d) |
| 2026-12-01 | 「9 張有效單方，皆上市中，無註銷」→「皆為單方」＋指向表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 9 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

