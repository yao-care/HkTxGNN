---
layout: default
title: Naphazoline
parent: 僅模型預測 (L5)
nav_order: 607
drugbank_id: DB06711
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Naphazoline：預測新適應症為頭皮單純性毛髮稀疏 (hypotrichosis simplex of the scalp)（證據等級 L5）。原適應症：資料未載明"
monitor_inn: "Naphazoline"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "alopecia", "primary hereditary glaucoma", "hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "open-angle glaucoma", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature"]
---

# Naphazoline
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

## Naphazoline：從鼻眼充血緩解到頭皮毛髮稀疏（hypotrichosis simplex of the scalp）
{: .text-alpha }

## 一句話總結

Naphazoline 是一種外用的 α 腎上腺素受體促效劑（血管收縮劑），在香港以眼藥水、滴鼻劑和鼻噴霧劑的形式上市，用於緩解眼睛和鼻腔充血。
TxGNN 模型預測它可能對**頭皮單純性毛髮稀疏 (hypotrichosis simplex of the scalp)** 有效，但目前**沒有任何臨床試驗或相關文獻**支持，僅有模型預測，建議暫緩（Hold）。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 資料未載明（香港許可證未提供核准適應症文字；依藥理資料，臨床用途為減輕眼睛紅腫充血） |
| 預測新適應症 | 頭皮單純性毛髮稀疏 (hypotrichosis simplex of the scalp) |
| TxGNN 預測分數 | 0.9983 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 36 張／共 37 張） |
| 許可證數 | 37 張（有效 36 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Naphazoline 作用機轉（非官方翻譯）：「α 腎上腺素受體促效劑」。英文原文："Adrenergic receptor alpha agonist"（[ChEMBL CHEMBL1706 (naphazoline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1706)，CC BY-SA 3.0；查閱日期 2026-12-01）。根據藥理資料，Naphazoline 是 α1A、α2A、α2C 腎上腺素受體的配體，透過收縮血管來減輕眼部和鼻腔的充血與紅腫。

**這個預測在機轉上並不合理。** 頭皮單純性毛髮稀疏是遺傳性的毛髮生長疾病，血管收縮並非可信的治療機轉，收縮頭皮血管甚至可能降低毛囊的血流灌注，反而不利於毛髮生長。臨床上與毛髮再生相關的血管作用藥物屬於血管擴張劑（如 minoxidil），而非血管收縮劑。

分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，並非生物學證據。其他排名前列的預測（先天性毛髮稀少伴粟丘疹、瀰漫性圓禿、脫髮、毛髮過多症等）同樣沒有機轉依據或臨床資料。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

（排名第 8 的預測「開角型青光眼」雖檢索到 1 篇文獻，即 PMID 1295525，但該研究探討的是局部皮質類固醇對雷射誘發周邊前粘連的影響，並未評估 Naphazoline，不能作為證據。）

---

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，皆未提供劑型與核准適應症文字。以下列出 5 張主要許可證：

<!-- review:begin hk-lic-20261117-naphazoline-1 -->

> **查核更正（2026-11-24）**：原文為「目前共有 20 張有效的單一成分許可證，皆未提供劑型與核准適應症文字。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-naphazoline-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-42149 | DROPNALIN EYE DROPS 0.1% | 單一成分 | SHERATON WORLDWIDE DRUGS CO LTD | 有效 |
| HK-64948 | ROHTO LYCEE EYE DROPS 0.012% | 單一成分 | MENTHOLATUM (ASIA PACIFIC) LIMITED | 有效 |
| HK-54157 | RINO-NAFTAZOLINA NASAL SPRAY 0.2% | 單一成分 | SHERATON WORLDWIDE DRUGS CO LTD | 有效 |
| HK-17005 | NAPHCON-A OPHTH SOLN | 複方 | ALCON HONG KONG LTD | 有效 |
| HK-01641 | NAPHAZOLINE EYE/NOSE DROPS 0.05% | 單一成分 | JEAN-MARIE PHARMACAL CO LTD | 有效 |

上表列出其中 5 張（共 37 張）。

<!-- licenses:end -->

從品名可知，產品涵蓋眼藥水、滴鼻劑與鼻噴霧劑。

---

<!-- review:begin hk-lf-20261225-naphazoline-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Naphazoline 在資料中有 37 項註冊，其中 36 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | naphazoline hydrochloride | 8 |
| 有效成分組合（註冊名單原文） | chlorphenamine maleate; naphazoline hydrochloride | 6 |
| 有效成分組合（註冊名單原文） | cyanocobalamin; dipotassium glycyrrhizate; naphazoline hydrochloride; pyridoxine hydrochloride | 6 |
| 有效成分組合（註冊名單原文） | naphazoline hydrochloride; pheniramine maleate | 3 |
| 有效成分組合（註冊名單原文） | chlorphenamine maleate; naphazoline hydrochloride; pyridoxine hydrochloride | 2 |
| 有效成分組合（註冊名單原文） | diphenhydramine hydrochloride; naphazoline hydrochloride | 1 |
| 有效成分組合（註冊名單原文） | 其餘 10 項 | 10 |
| 註冊證持有商 | SATO PHARMACEUTICAL (HK) CO LTD | 9 |
| 註冊證持有商 | SHERATON WORLDWIDE DRUGS CO LTD | 4 |
| 註冊證持有商 | MENTHOLATUM (ASIA PACIFIC) LIMITED | 4 |
| 註冊證持有商 | FORTUNE NATIONAL (HONG KONG) LIMITED | 3 |
| 註冊證持有商 | ENG AN TRADING COMPANY LIMITED | 3 |
| 註冊證持有商 | 其餘 11 項 | 13 |
| 製劑類別 | 複方 | 28 |
| 製劑類別 | 單一成分 | 8 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 36 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-naphazoline-1 -->

## 安全性考量

- **禁忌症／需謹慎的疾病（來自知識圖譜的藥物－疾病禁忌關聯，非仿單內容）**：高血壓、高血糖、糖尿病、糖尿病酮酸中毒、閉角型青光眼（angle-closure glaucoma）、心血管疾病、心臟病、甲狀腺機能亢進、葛瑞夫茲氏症（Graves disease）、甲狀腺毒症、眼部感染性疾病、結膜炎。
- **作用標的**：α1A、α2A、α2C 腎上腺素受體（人類），另有小鼠 TAAR4 的藥理關聯。上述為受體標的資料，並非具體的藥物交互作用，未提供具體的交互作用藥物清單。
- **青光眼風險**：擬交感神經藥物可能造成瞳孔放大並增加隅角閉鎖風險。若考慮用於青光眼相關適應症，須特別留意。

仿單警語與禁忌的完整內容請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自 TxGNN 模型（深度學習），沒有臨床試驗或文獻，且血管收縮劑用於毛髮生長缺乏合理機轉，甚至可能適得其反。
- 排名前 10 的預測皆無實際研究支持；青光眼相關預測還有明確的安全疑慮。

**若要推進需要：**
- 取得 DrugBank 的詳細作用機轉資料，並重新評估機轉關聯。
- 取得香港衛生署仿單（警語、禁忌），補齊安全性資料。
- 先做前臨床（毛囊模型、局部給藥）研究，確認是否有任何生物學合理性，再考慮臨床試驗。
- 確認給藥途徑與劑型是否適合頭皮局部使用。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「目前共有 20 張有效的單一成分許可證，皆未提供劑型與核准適應症文字。」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1706 (naphazoline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1706) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 36 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

