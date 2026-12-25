---
layout: default
title: Ergometrine
parent: 僅模型預測 (L5)
nav_order: 334
drugbank_id: DB01253
evidence_level: L5
indication_count: 10
monitor_inn: "Ergometrine"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "nephrogenic syndrome of inappropriate antidiuresis", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "migraine disorder", "migraine with brainstem aura", "leprosy", "pulmonary hypertension"]
last_modified_at: 2026-11-24
description: "Ergometrine：預測新適應症為毛髮過多症（證據等級 L5）。原適應症：資料中未載明核准適應症文字"
---

# Ergometrine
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

## Ergometrine：從子宮收縮劑用途到毛髮過多症（預測，證據極弱）
{: .text-alpha }

## 一句話總結

Ergometrine 是麥角鹼類子宮收縮藥物，香港已有含本藥成分的複方注射劑許可證（SYNTOMETRINE INJ，另含 oxytocin），但資料中沒有登記核准適應症文字。
TxGNN 模型預測它可能對**毛髮過多症 (Hypertrichosis)** 有效，分數很高，但目前**沒有任何臨床試驗或直接文獻**支持，屬於純模型預測。

<!-- review:begin hk-lic-20261124b-ergometrine-1 -->

> **查核更正（2026-11-24）**：原文為「Ergometrine 是麥角鹼類子宮收縮藥物，香港已有 1 張單方注射劑許可證，但資料中沒有登記核准適應症文字。」。已更正：依衞生署藥物辦公室註冊名單的成分欄，含本藥成分的許可證皆為複方；原句的單一成分／複方說法或張數跟註冊名單不符（舊報告依證據包以「;;」切成分，每張都算成單方）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124b-ergometrine-1 -->

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 資料中未載明核准適應症文字 |
| 預測新適應症 | 毛髮過多症 |
| TxGNN 預測分數 | 0.9996 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。根據已知資訊，Ergometrine 屬於麥角鹼類子宮收縮藥物，作用於 α 腎上腺素、血清素及多巴胺受體。這些路徑與毛髮過度生長並無已知關聯。

先天性全身性多毛症（Ambras 型）等相關疾病多由基因調控異常造成，並非藥理上可由 ergometrine 矯正。因此，這個高分預測來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據，**缺乏合理的機轉支持**。

資料中排名較後的候補預測（偏頭痛、肺高壓等）也沒有直接證據支持。其中偏頭痛在麥角鹼類藥物上有類別層面的合理性，但 ergometrine 本身並非偏頭痛的既定用藥。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

（備註：其他排名較低的預測，如偏頭痛、肺高壓，所檢索到的文獻為間接資料，例如 methysergide 專論、產後腦血管病變個案報告，多屬安全性警訊而非療效證據，亦非直接研究毛髮過多症。）

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-01698 | SYNTOMETRINE INJ | 複方 | DCH AURIGA (HONG KONG) LIMITED - HEALTHCARE DIVISION | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-ergometrine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Ergometrine 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | ergometrine maleate; oxytocin | 1 |
| 註冊證持有商 | DCH AURIGA (HONG KONG) LIMITED - HEALTHCARE DIVISION | 1 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-ergometrine-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（非仿單文字）：高血壓、癲癇、腎臟疾病、肝臟疾病、膽囊疾病、腦中風與腦血管疾病、腦梗塞、閉塞性動脈硬化症、HELLP 症候群等。
- **藥物交互作用**：共記錄 83 筆。主要（Major）交互作用包括 Isometheptene、Epinephrine、Ephedrine、Lorcaserin、Clarithromycin、Cobicistat。中度交互作用包括 Doxycycline、Tetracycline、Aprepitant、Dexamethasone、Cimetidine、Miconazole、Clotrimazole 等。
- 由於本藥具血管收縮作用，對有心血管、腦血管風險的族群需特別留意。

其餘警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高，但沒有任何臨床試驗或直接文獻，機轉上也找不到合理連結，證據等級為 L5。
- 藥物的血管收縮作用帶來安全疑慮，不建議在缺乏證據下推進。

**若要推進需要：**
- 取得完整作用機轉資料（MOA）。
- 取得香港仿單的核准適應症、警語與禁忌。
- 若有意探索偏頭痛等麥角鹼類相關方向，需先有直接針對 ergometrine 的研究，並做嚴謹的血管安全性評估。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「Ergometrine 是麥角鹼類子宮收縮藥物，香港已有 1 張單方注射劑許可證」→「Ergometrine 是麥角鹼類子宮收縮藥物，香港已有含本」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

