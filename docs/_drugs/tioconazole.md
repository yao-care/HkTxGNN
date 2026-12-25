---
layout: default
title: Tioconazole
parent: 僅模型預測 (L5)
nav_order: 880
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "TIOCONAZOLE"
predicted_indications: ["vulvitis", "postmenopausal atrophic vaginitis"]
description: "Tioconazole：預測新適應症為外陰炎 (vulvitis)（證據等級 L5）。香港藥劑製品註冊：4 張（有效 4 張）"
---

# Tioconazole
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

## Tioconazole: 外陰炎 (vulvitis)
{: .text-alpha }

## 一句話總結

Tioconazole 是咪唑類外用抗黴菌藥，透過抑制 CYP51 阻斷黴菌麥角固醇合成。
TxGNN 模型預測它可能對**外陰炎 (vulvitis)** 有效，
目前無相關臨床試驗登記，有 **20 篇文獻**，但多數研究的對象是陰道念珠菌感染，並非單純外陰炎，證據屬間接。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 外陰炎 (vulvitis) |
| TxGNN 預測分數 | 0.9920 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效 4 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Tioconazole 作用機轉（非官方翻譯）：「細胞色素 P450 51 抑制劑」。英文原文："Cytochrome P450 51 inhibitor"（[ChEMBL CHEMBL1200438 (tioconazole): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200438)，CC BY-SA 3.0；查閱日期 2026-11-19）。此酶負責把 lanosterol 轉為細胞壁成分麥角固醇，缺乏麥角固醇則病原體無法存活。此外，它也會抑制人類 CYP8B1（膽酸合成途徑中的酵素）。

若外陰炎由念珠菌引起，這個抗黴菌機轉在理論上適用。然而，納入的研究多是陰道念珠菌感染的病人，而非單純外陰炎，因此對外陰炎這個疾病本身屬間接證據。若是非感染性外陰炎（接觸性、刺激性或發炎性），則與此藥物沒有合理的機轉關聯。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

以下文獻均未直接以外陰炎為研究對象，僅供間接參考：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [3524439](https://pubmed.ncbi.nlm.nih.gov/3524439/) | 1986 | RCT | Antimicrob Agents Chemother | 80 位病人隨機分組，單劑 6.5% tioconazole 軟膏與 3 日 clotrimazole 陰道錠相比，4 週後無症狀比例相近（84% vs 85%） |
| [6347833](https://pubmed.ncbi.nlm.nih.gov/6347833/) | 1983 | RCT | Gynakol Rundsch | 雙盲比較 tioconazole 與安慰劑，並評估全身吸收 |
| [3510114](https://pubmed.ncbi.nlm.nih.gov/3510114/) | 1986 | Review | Drugs | 回顧 tioconazole 的抗菌活性；臨床試驗顯示外用製劑對皮膚淺層黴菌及陰道念珠菌感染有效且安全 |
| [40464716](https://pubmed.ncbi.nlm.nih.gov/40464716/) | 2025 | Review | Expert Rev Anti Infect Ther | 討論外陰陰道念珠菌症非侵入性唑類抗黴菌藥的未來治療選項 |
| [3984688](https://pubmed.ncbi.nlm.nih.gov/3984688/) | 1985 | 臨床研究 | Acta Obstet Gynecol Scand | 2% tioconazole 陰道乳膏治療有症狀念珠菌感染，黴菌學治癒率 88.5% |
| [6094282](https://pubmed.ncbi.nlm.nih.gov/6094282/) | 1984 | 隨機（開放）研究 | J Int Med Res | 單劑外用 tioconazole 對比 5 天口服 ketoconazole，兩組皆有效，外用組症狀改善較快 |
| [3485546](https://pubmed.ncbi.nlm.nih.gov/3485546/) | 1986 | 開放非對照研究 | J Int Med Res | 2% 乳膏治療陰道滴蟲或混合感染，短期治癒率 95% |
| [6347834](https://pubmed.ncbi.nlm.nih.gov/6347834/) | 1983 | 開放比較試驗 | Gynakol Rundsch | 比較 tioconazole 與 econazole 的 3 日療程 |
| [30553009](https://pubmed.ncbi.nlm.nih.gov/30553009/) | 2019 | 製劑研究 | Int J Pharm | 開發含 tioconazole 的陰道膜劑，作為替代劑型 |
| [10990271](https://pubmed.ncbi.nlm.nih.gov/10990271/) | 2000 | 體外研究 | Microb Drug Resist | 探討念珠菌臨床分離株對非處方唑類藥物的交叉抗藥性 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-22534 | TROSYD DERMAL CREAM 1% | 單一成分 | JOHNSON & JOHNSON CONSUMER (HONG KONG) LIMITED | 有效 |
| HK-66184 | TERBUL CREAM 10MG/G | 單一成分 | HIND WING CO LTD | 有效 |
| HK-57887 | GYNO-ELLYCIE VAGINAL OINTMENT 6.5% | 單一成分 | BRIGHT FUTURE PHARMACEUTICALS FACTORY O/B BRIGHT FUTURE PHARMACEUTICAL… | 有效 |
| HK-58904 | ELLYCIE NAIL SOLUTION 28% | 單一成分 | BRIGHT FUTURE PHARMACEUTICALS FACTORY O/B BRIGHT FUTURE PHARMACEUTICAL… | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-tioconazole-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Tioconazole 在資料中有 4 項註冊，其中 4 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | tioconazole | 4 |
| 註冊證持有商 | BRIGHT FUTURE PHARMACEUTICALS FACTORY O/B BRIGHT FUTURE PHARMACEUTICAL LABORATORIES LIMITED | 2 |
| 註冊證持有商 | JOHNSON & JOHNSON CONSUMER (HONG KONG) LIMITED | 1 |
| 註冊證持有商 | HIND WING CO LTD | 1 |
| 製劑類別 | 單一成分 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 4 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-tioconazole-1 -->

## 安全性考量

- **藥物交互作用**：已查詢到 2 筆。與 omeprazole 的交互作用等級未明；另外 tioconazole 會抑制人類 CYP8B1（膽酸合成相關酵素），臨床意義尚待確認。

其他警語與禁忌症資料不足，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
沒有任何研究直接以外陰炎為對象，現有文獻針對的是陰道念珠菌感染，因此證據等級為 L5。模型分數雖高（0.9920），但僅能視為待驗證的研究假說；只有在念珠菌所致的外陰炎，機轉上才有合理關聯。

**若要推進需要：**
- 明確界定目標族群（念珠菌性外陰炎 vs 非感染性外陰炎）
- 以外陰炎為終點的對照臨床研究或回溯性資料
- 取得香港核准仿單，確認各產品的適應症、警語與禁忌症
- 確認各劑型（乳膏、陰道軟膏）與外陰部使用的路徑相容性

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL1200438 (tioconazole): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200438) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 4 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

