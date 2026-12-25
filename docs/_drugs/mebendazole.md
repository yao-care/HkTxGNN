---
layout: default
title: Mebendazole
parent: 僅模型預測 (L5)
nav_order: 554
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Mebendazole"
predicted_indications: ["acne (disease)"]
description: "Mebendazole：預測新適應症為Acne (disease)（證據等級 L5）。香港藥劑製品註冊：8 張（有效 8 張）"
---

# Mebendazole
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

## Mebendazole: Acne (disease)
{: .text-alpha }

> 說明：TxGNN 預測分數最高的是痤瘡（0.9920），但該預測沒有任何相關證據支持。

## 一句話總結

Mebendazole 是苯并咪唑類驅蟲藥，原本用於蟯蟲症、蛔蟲症和鞭蟲症。
目前有 **0 個登記臨床試驗**，但有 **約 20 篇文獻**，包括 WHO 治療指引和多篇觀察性研究。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Acne (disease) |
| TxGNN 預測分數 | 0.9920 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 8 張／共 8 張） |
| 許可證數 | 8 張（有效 8 張） |
| 建議決策 | Proceed with Guardrails |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Mebendazole 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Mebendazole 是一種 benzimidazole 類驅蟲藥。[…] Mebendazole 干擾蠕蟲體內細胞微管蛋白的形成，並導致其腸道出現超微結構退化性變化。結果，其葡萄糖攝取以及消化和生殖功能受到破壞，導致蠕蟲無法活動、產卵受到抑制及死亡。」英文原文："Mebendazole, a benzimidazole, is an anthelmintic. […] Mebendazole interferes with cellular tubulin formation in the helminth and causes ultrastructural degenerative changes in its intestine. As a result, its glucose uptake and the digestive and reproductive functions are disrupted, leading to immobilization, inhibition of egg production and death of the helminth."（[DailyMed: Vermox (mebendazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a720c424-517a-461b-8e13-6c37caf8aa3f)，版本日期 2021-10-05；查閱日期 2026-11-19）。根據已知資訊與文獻，Mebendazole 屬於苯并咪唑類驅蟲藥，一般認為它透過結合寄生蟲的 β-微管蛋白、破壞微管，進而影響寄生蟲的葡萄糖攝取與細胞內運輸。

蟯蟲、蛔蟲、鞭蟲與多房棘球絛蟲 (*Echinococcus multilocularis*) 都是寄生蟲，同屬抗寄生蟲治療範疇。苯并咪唑類（albendazole 與 mebendazole）本來就是包蟲症化學治療的主要藥物，WHO 1996 年指引也列入這兩種藥。

需要留意：這個方向更像是抗寄生蟲藥物類別內的適應症延伸，而非全新的再利用。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

下表列出較相關的文獻，依證據層級排序。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [8789923](https://pubmed.ncbi.nlm.nih.gov/8789923/) | 1996 | 指引 (WHO) | Bull World Health Organ | 囊型與泡型包蟲症治療指引，化學治療採用 albendazole 或 mebendazole |
| [10980173](https://pubmed.ncbi.nlm.nih.gov/10980173/) | 2000 | 開放標示觀察性研究＋文獻回顧 | J Antimicrob Chemother | 35 名患者長期使用 mebendazole 或 albendazole，比較不同療程結果 |
| [9875648](https://pubmed.ncbi.nlm.nih.gov/9875648/) | 1998 | 個案觀察 | J Hepatol | 無法切除的肝泡型包蟲症患者持續使用 mebendazole 13 年，顯示長期治療可能具殺寄生蟲效果 |
| [15532108](https://pubmed.ncbi.nlm.nih.gov/15532108/) | 2004 | 長期追蹤分析 | J Hepatol | 瑞士化學治療試驗 (1976–2001) 的免疫監測分析，苯并咪唑長期化療對無法切除的患者有益 |
| [39311470](https://pubmed.ncbi.nlm.nih.gov/39311470/) | 2024 | Review | Parasite | 苯并咪唑僅抑制寄生蟲生長，停藥後可能復發，並可能造成肝功能異常 |
| [39606163](https://pubmed.ncbi.nlm.nih.gov/39606163/) | 2024 | Review | World J Hepatol | 泡型包蟲症藥物治療現況 |
| [40093668](https://pubmed.ncbi.nlm.nih.gov/40093668/) | 2025 | Review | World J Gastroenterol | 肝包蟲症處置，手術為核心治療 |
| [34808118](https://pubmed.ncbi.nlm.nih.gov/34808118/) | 2022 | Review | Acta Trop | 目前仍無可取代 albendazole 與 mebendazole 的非手術療法 |
| [7197224](https://pubmed.ncbi.nlm.nih.gov/7197224/) | 1981 | 藥動學研究（動物與人） | Eur J Clin Pharmacol | 血漿濃度高於 0.25 μmol/L 時，沙鼠體內寄生蟲重量降至 1–10% |
| [1724571](https://pubmed.ncbi.nlm.nih.gov/1724571/) | 1991 | 動物實驗 | Trop Med Parasitol | 比較 mebendazole、isoprinosine 及兩者合併對實驗性泡型包蟲症的影響 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-37784 | ADVANCE ANTHELMINTIC TAB 100MG | 單一成分 | ADVANCE PHARMACEUTICAL COMPANY LIMITED | 有效 |
| HK-37786 | BENDAX TAB 100MG | 單一成分 | ADVANCE PHARMACEUTICAL COMPANY LIMITED | 有效 |
| HK-67476 | MEBENCUR TABLETS 100MG | 單一成分 | JULIUS CHEN & COMPANY (HK) LIMITED | 有效 |
| HK-37785 | PROLYTER MEBENDAZOLE TAB 100MG | 單一成分 | ADVANCE PHARMACEUTICAL COMPANY LIMITED | 有效 |
| HK-26297 | MEBENZOL TAB 100MG | 單一成分 | CHRISTO PHARM LTD | 有效 |

上表列出其中 5 張（共 8 張）。

<!-- licenses:end -->

<!-- review:begin hk-lic-20261201s-mebendazole-1 -->

> **查核更正（2026-12-01）**：原文為「共 8 張有效單方許可證，無已註銷者；上表僅列出前 5 張。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-mebendazole-1 -->

<!-- review:begin hk-lf-20261225-mebendazole-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Mebendazole 在資料中有 8 項註冊，其中 8 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | mebendazole | 8 |
| 註冊證持有商 | ADVANCE PHARMACEUTICAL COMPANY LIMITED | 3 |
| 註冊證持有商 | JULIUS CHEN & COMPANY (HK) LIMITED | 3 |
| 註冊證持有商 | CHRISTO PHARM LTD | 1 |
| 註冊證持有商 | HITPHARM PHARMACEUTICAL CO LTD | 1 |
| 製劑類別 | 單一成分 | 8 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 8 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-mebendazole-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**：肝病、膽囊疾病（來自知識圖譜，非仿單文字）
- **藥物交互作用**：共查得 10 筆，其中 9 筆為中度、1 筆為輕度。
  - 中度：Metronidazole、Phenobarbital、Carbamazepine、Phenytoin、Fosphenytoin、Primidone、Ritonavir、Iodide I-131、Iodide I-123
  - 輕度：Cimetidine
- 文獻指出長期使用苯并咪唑可能造成肝功能異常，需定期監測肝功能與血球計數。

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 但目前沒有登記的臨床試驗或可確認的 RCT，且 albendazole 通常較優先使用，因此證據僅到 L3。

**若要推進需要：**
- 取得香港原廠仿單的警語、禁忌與核准適應症
- 補充詳細作用機轉資料
- 由專科醫師主導治療，長期監測肝功能與血球計數，可行時進行血中藥物濃度監測
- 審視與抗癲癇藥（phenytoin、carbamazepine 等）及 ritonavir 併用的風險
- 與 albendazole 做療效與安全性比較

## 其他預測結果（僅供參考）

| 預測適應症 | TxGNN 分數 | 證據等級 | 建議 | 說明 |
|-----------|-----------|---------|------|------|
| 痤瘡 (Acne) | 0.9920 | L5 | Hold | 唯一檢索到的文獻是無關的裂頭蚴病個案，機轉上無合理關聯 |

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Vermox (mebendazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a720c424-517a-461b-8e13-6c37caf8aa3f) |
| 2026-12-01 | 「8 張有效單方，無已註銷，列 5 張」→ 刪除 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 8 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

