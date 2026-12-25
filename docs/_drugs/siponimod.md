---
layout: default
title: Siponimod
parent: 僅模型預測 (L5)
nav_order: 816
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Siponimod：預測新適應症為肺動脈高壓 (Pulmonary Hypertension)（證據等級 L5）。原適應症：資料未載明"
monitor_inn: "Siponimod"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "kyphoscoliotic heart disease", "migraine with brainstem aura", "Prinzmetal angina", "rheumatoid arthritis", "atrophoderma vermiculata"]
---

# Siponimod
{: .fs-9 }

證據等級: **L5** | 預測適應症: **7** 個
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

## Siponimod：從（原適應症未載明）到肺動脈高壓
{: .text-alpha }

## 一句話總結

Siponimod 是一種 S1P 受體調節劑，在香港以 MAYZENT 錠劑上市，但本次整理的資料中未載明其核准適應症。
TxGNN 模型預測它可能對**肺動脈高壓 (Pulmonary Hypertension)** 有效，預測分數很高，但目前**沒有臨床試驗和文獻**支持，僅屬模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 資料未載明 |
| 預測新適應症 | 肺動脈高壓 (Pulmonary Hypertension) |
| TxGNN 預測分數 | 0.9968 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Siponimod 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Siponimod 是一種 S1P 受體調節劑。Siponimod 以高親和力與 S1P 受體 1 及 5 結合。Siponimod 會阻斷淋巴球自淋巴結移出的能力，從而減少周邊血液中的淋巴球數目。」英文原文："Siponimod is an S1P receptor modulator. Siponimod binds with high affinity to S1P receptors 1 and 5. Siponimod blocks the capacity of lymphocytes to egress from lymph nodes, reducing the number of lymphocytes in peripheral blood."（[DailyMed: Mayzent (siponimod) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44492772-5aed-4627-bd85-e8e89f308bb3)，版本日期 2026-06-30；查閱日期 2026-11-19）。根據已知資訊，Siponimod 是選擇性 S1P1/S1P5 受體調節劑，S1P 訊號與肺血管重塑及內皮屏障功能有關，因此在機轉上有理論上的關聯。

不過，Siponimod 與肺動脈高壓之間沒有已記載的直接連結。S1P 受體調節劑也可能引起心搏過緩，並影響心血管與肺部功能，因此這個預測的安全性令人擔憂。

整體而言，這個預測目前只是模型輸出，缺乏臨床或文獻佐證。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

## 其他預測適應症概況

以下為 TxGNN 其他高分預測，供後續優先排序參考：

| 排名 | 預測適應症 | 分數 | 證據等級 | 備註 |
|------|-----------|------|---------|------|
| 2 | 偏頭痛 (Migraine disorder) | 0.9966 | L4 | 僅有 1 篇間接個案報告，另 1 篇為泛論性神經科回顧 |
| 4 | 腦幹型先兆偏頭痛 | 0.9956 | L5 | 僅有間接文獻 |
| 7 | 類風濕性關節炎 | 0.9916 | L5 | 有 S1P 訊號在免疫疾病的回顧，機轉合理但無 RA 專屬資料；建議列為研究問題 |

其餘預測（脊柱後凸性心臟病、Prinzmetal 心絞痛、萎縮性蠕蟲狀皮膚病、眉部紅斑性毛囊角化症）皆僅有模型預測，無機轉依據或臨床證據。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66876 | MAYZENT TABLETS 2MG | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |

<!-- licenses:end -->

持證商為 NOVARTIS PHARMACEUTICALS (HK) LIMITED。

---

<!-- review:begin hk-lf-20261225-siponimod-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Siponimod 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | siponimod (as fumaric acid) | 1 |
| 註冊證持有商 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-siponimod-1 -->

## 安全性考量

- **藥物交互作用**：已查得 100 筆交互作用紀錄，以下列出部分主要項目：
  - **重大 (Major)**：Famotidine、Ranitidine、Cimetidine、Hydrocortisone、Dexamethasone、Betamethasone、Budesonide、Triamcinolone、Aprepitant、Clarithromycin、Dolasetron、Palonosetron、Oxandrolone、Levofloxacin
  - **中度 (Moderate)**：Loperamide、Bisacodyl、Picosulfuric acid、Sodium sulfate、Naltrexone、Polyethylene glycol (3350 含電解質)
- **機轉相關的安全疑慮**：S1P 受體調節劑可能引起心搏過緩與房室傳導影響，對心血管類適應症（如肺動脈高壓、Prinzmetal 心絞痛）需特別審慎。

其餘警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 肺動脈高壓的預測只有模型分數，沒有任何臨床試驗或文獻，證據等級為 L5。
- Siponimod 的心臟相關風險使心肺類適應症的風險效益不明確。

**若要推進需要：**
- 取得香港衛生署仿單，確認核准適應症、警語與禁忌症
- 補充詳細的作用機轉資料（MOA）
- 進行 S1P 訊號與肺血管重塑的前臨床研究，並評估心血管安全性
- 若要尋找較有潛力的方向，可優先評估類風濕性關節炎等免疫相關適應症，並系統性檢索偏頭痛相關的直接證據

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Mayzent (siponimod) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44492772-5aed-4627-bd85-e8e89f308bb3) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

