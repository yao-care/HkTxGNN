---
layout: default
title: Hexachlorophene
parent: 僅模型預測 (L5)
nav_order: 437
evidence_level: L5
indication_count: 10
monitor_inn: "HEXACHLOROPHENE"
predicted_indications: ["seborrheic keratosis", "vulvar inverted follicular keratosis", "skin disease", "seborrheic dermatitis", "reticulate pigment disorder", "lichen myxedematosus", "cutaneous focal mucinosis", "diffuse cutaneous mucinosis", "scleredema adultorum", "erythema palmare hereditarium"]
last_modified_at: 2026-11-24
description: "Hexachlorophene：預測新適應症為脂漏性角化症 (Seborrheic Keratosis)（證據等級 L5）。原適應症：香港許可證未載明核准適應症"
---

# Hexachlorophene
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

## Hexachlorophene：從外用抗菌消毒到脂漏性角化症
{: .text-alpha }

## 一句話總結

Hexachlorophene 是一種雙酚類外用抗菌消毒劑，歷史上用於手術前手部消毒與皮膚清潔。
TxGNN 模型預測它可能對**脂漏性角化症 (Seborrheic Keratosis)** 有效，但這項預測目前沒有任何臨床試驗或文獻支持。
在所有預測中，證據相對較多的是**皮膚疾病 (Skin Disease)**，有 **1 個臨床試驗**和 **20 篇文獻**，但多為 1970 年代的歷史回顧與毒性報告。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證未載明核准適應症 |
| 預測新適應症 | 脂漏性角化症 (Seborrheic Keratosis) |
| TxGNN 預測分數 | 0.9997 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

> 說明：排名第 1 的預測（脂漏性角化症）完全沒有研究證據。下文另附排名第 3「皮膚疾病」與第 4「脂漏性皮膚炎」的證據供參考，這兩項的證據等級也未達可推進程度（見下方說明）。

---

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Hexachlorophene 作用機轉（非官方翻譯）：「細菌烯醯-[醯基載體蛋白]還原酶抑制劑」。英文原文："Bacterial enoyl-[acyl-carrier-protein] reductase inhibitor"（[ChEMBL CHEMBL496 (hexachlorophene): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL496)，CC BY-SA 3.0；查閱日期 2026-11-19）。根據已知資訊，Hexachlorophene 是雙酚類抗菌消毒劑，主要作用於細菌細胞膜並抑制酶活性。另有資料顯示，它可能作為 SHP2 抑制劑，在 KRAS 突變癌細胞中抑制 RAS/MEK/ERK 與 PI3K/AKT 訊號路徑，但這與皮膚疾病的關聯尚未建立。

脂漏性角化症是良性的表皮腫瘤，沒有已知的感染性成因，因此抗菌作用與其病理機轉沒有合理的關聯。這個高分預測的分數來自 TxGNN 模型（深度學習），可能只是反映模型從相關疾病之間學到的相似性，不是生物學證據，也不代表藥理上有效。

其他排名較前的預測也類似：
- **皮膚疾病**：抗菌作用對細菌性皮膚定殖與感染預防有歷史依據，但「皮膚疾病」分類過於籠統。
- **脂漏性皮膚炎**：與 Malassezia 酵母菌及發炎有關，抗菌劑歷史上曾被使用，但 Hexachlorophene 的抗真菌活性並不明確，關聯性薄弱。
- **網狀色素異常、黏液水腫性苔癬、黏液性疾病等**：無任何機轉依據。

---

## 臨床試驗證據

以下為排名第 1 預測（脂漏性角化症）：目前無相關臨床試驗登記。

以下為排名第 3 預測（皮膚疾病）的相關試驗：

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT01049438](https://clinicaltrials.gov/study/NCT01049438) | 不適用 | 完成 | 31 | 以鼻用莫匹羅星、Hexachlorophene 沐浴乳與全身性抗生素組合，預防復發性社區型 MRSA 感染；無法分離出 Hexachlorophene 單獨的效果 |

---

## 文獻證據

脂漏性角化症：目前無相關文獻。

以下為「皮膚疾病」預測下的部分文獻（多為歷史回顧與毒性報告）：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [6643773](https://pubmed.ncbi.nlm.nih.gov/6643773/) | 1983 | Review | J Am Acad Dermatol | 回顧手術前皮膚消毒劑，說明皮膚無法完全滅菌，消毒目標是降低表面菌量 |
| [4934184](https://pubmed.ncbi.nlm.nih.gov/4934184/) | 1971 | Review | Arch Environ Health | Hexachlorophene 毒性回顧 |
| [321172](https://pubmed.ncbi.nlm.nih.gov/321172/) | 1977 | 回顧/風險效益分析 | Clin Pediatr | 毒性風險明確，對危及生命的葡萄球菌流行效益證據不足，常規使用不合理 |
| [958085](https://pubmed.ncbi.nlm.nih.gov/958085/) | 1976 | Review | Med J Aust | 3% Hexachlorophene 乳劑用於新生兒皮膚護理，早產兒出現中樞神經系統空泡化 |
| [1143981](https://pubmed.ncbi.nlm.nih.gov/1143981/) | 1975 | 病例報告 | Pediatrics | 育嬰室皮膚疾病復發，Hexachlorophene 沐浴無效；環境與無菌技術控制更重要 |
| [958762](https://pubmed.ncbi.nlm.nih.gov/958762/) | 1976 | 序列研究 | Pediatrics | 停用 Hexachlorophene 後新生兒葡萄球菌定殖與感染顯著上升 |
| [123433](https://pubmed.ncbi.nlm.nih.gov/123433/) | 1975 | Review | Arch Dermatol | 抑菌物質（尤其 Hexachlorophene）有輕度致粉刺性 |
| [7356349](https://pubmed.ncbi.nlm.nih.gov/7356349/) | 1980 | 對照研究 | Arch Dermatol | 家庭復發性葡萄球菌感染，Hexachlorophene 淋浴屬於合併處置之一 |

脂漏性皮膚炎（排名第 4）僅有一篇文獻：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [13853303](https://pubmed.ncbi.nlm.nih.gov/13853303/) | 1960 | 歷史臨床報告 | Arch Pediatr | 嬰幼兒頭部脂漏的新治療，設計不明，無摘要可供判讀 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-23582 | C B OINTMENT | 複方 | KAI YUEN PHARMACEUTICAL CO | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-hexachlorophene-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Hexachlorophene 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | camphor; chlorphenamine maleate; hexachlorophene; lignocaine hydrochloride; menthol; methyl salicylate | 1 |
| 註冊證持有商 | KAI YUEN PHARMACEUTICAL CO | 1 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-hexachlorophene-1 -->

## 安全性考量

- **知識圖譜紀錄的禁忌關係**：知識圖譜中記錄有「燒傷 (burn)」的禁忌關係（此為圖譜關聯，並非仿單文字）。
- **藥物交互作用**：資料庫僅記錄藥理學標靶關係，Hexachlorophene 與 N-醯基磷脂醯乙醇胺磷脂酶 D (NAPEPLD) 相關，未提供臨床交互作用分級。
- **經皮吸收與神經毒性**：文獻顯示經皮吸收可造成神經毒性，嬰兒與早產兒風險尤其高（中樞神經系統空泡化）。美國 FDA 核准下的使用已被停用。

其餘警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 排名第 1 的預測（脂漏性角化症）證據等級為 L5，僅有模型預測，無試驗、無文獻，且機轉上缺乏合理依據。
- 「皮膚疾病」與「脂漏性皮膚炎」的文獻多為 1970 年代前後的歷史回顧或毒性報告，唯一試驗是合併療法，無法分離 Hexachlorophene 的單獨效果，且明確的神經毒性風險不利於擴大使用。這些文獻並未直接針對該預測疾病作對照研究，因此整體證據仍應視為 L5。

**若要推進需要：**
- 取得香港原廠仿單，確認核准適應症、警語與禁忌
- 補齊作用機轉資料，釐清與皮膚腫瘤性疾病的關聯
- 如要探討，須先有針對特定皮膚疾病的前臨床或對照研究
- 評估經皮吸收的神經毒性風險，並排除嬰幼兒族群

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL496 (hexachlorophene): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL496) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

