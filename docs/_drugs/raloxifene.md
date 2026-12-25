---
layout: default
title: Raloxifene
parent: 僅模型預測 (L5)
nav_order: 752
drugbank_id: DB00481
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "Raloxifene"
predicted_indications: ["duodenal ulcer (disease)", "hypoalphalipoproteinemia", "duodenal obstruction", "duodenogastric reflux"]
description: "Raloxifene：預測新適應症為Duodenal ulcer (disease)（證據等級 L5）。香港藥劑製品註冊：3 張（有效 3 張）"
---

# Raloxifene
{: .fs-9 }

證據等級: **L5** | 預測適應症: **4** 個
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

## Raloxifene: Duodenal ulcer (disease)
{: .text-alpha }

## 一句話總結

Raloxifene 是一種選擇性雌激素受體調節劑（SERM），原本用於停經後骨質疏鬆症的治療。
TxGNN 模型預測它可能對**十二指腸潰瘍 (Duodenal Ulcer)** 有效，但目前**沒有任何臨床試驗或文獻**支持，屬於純模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Duodenal ulcer (disease) |
| TxGNN 預測分數 | 0.9972 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Raloxifene 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Raloxifene 為一種雌激素促效劑／拮抗劑，通常稱為選擇性雌激素受體調節劑（SERM）。Raloxifene 的生物作用主要經由與雌激素受體結合而介導。此結合可在某些組織中活化雌激素路徑（促效作用），而在其他組織中阻斷雌激素路徑（拮抗作用）。」英文原文："Raloxifene is an estrogen agonist/antagonist, commonly referred to as a selective estrogen receptor modulator (SERM). The biological actions of raloxifene are largely mediated through binding to estrogen receptors. This binding results in activation of estrogenic pathways in some tissues (agonism) and blockade of estrogenic pathways in others (antagonism)."（[DailyMed: Evista (raloxifene hydrochloride) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fcaaa6dc-74e8-4fb8-800c-5574bf0f8de9)，版本日期 2026-02-11；查閱日期 2026-11-19）。根據已知資訊，Raloxifene 是作用於骨骼、乳房與子宮組織的 SERM，在停經後骨質疏鬆症中的療效已被證實。

至於十二指腸潰瘍，目前沒有已確立的機轉連結。經由雌激素受體訊號影響胃或十二指腸黏膜保護的可能性，僅屬推測，現有資料無法支持。0.9972 的高分來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非生物學證據，不等於治療上有效。

其他同時被預測的疾病（如低 α 脂蛋白血症、十二指腸阻塞、十二指腸胃逆流）同樣缺乏臨床證據。其中十二指腸阻塞多為結構性或機械性問題，預期不會對 SERM 有反應。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-65669 | RALOXIFENE STADA TABLETS 60MG | 單一成分 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |
| HK-44728 | EVISTA TAB 60MG | 單一成分 | LOTUS PHARMACEUTICAL HK LIMITED | 有效 |
| HK-60424 | APO-RALOXIFENE TAB 60MG | 單一成分 | HIND WING CO LTD | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-raloxifene-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Raloxifene 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | raloxifene hydrochloride | 3 |
| 註冊證持有商 | HONG KONG MEDICAL SUPPLIES LTD | 1 |
| 註冊證持有商 | LOTUS PHARMACEUTICAL HK LIMITED | 1 |
| 註冊證持有商 | HIND WING CO LTD | 1 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-raloxifene-1 -->

## 安全性考量

- **知識圖譜標示的禁忌相關疾病**（來自藥物－疾病關聯，非仿單原文）：
  - 血栓與栓塞相關：血栓性靜脈炎、肺栓塞、血栓形成傾向、抗磷脂症候群、視網膜動脈阻塞
  - 腦血管與心血管相關：中風、腦血管疾病、腦梗塞、短暫性腦缺血發作、椎基底動脈循環不全、冠狀動脈疾病、心房顫動
  - 其他：高血壓、肝臟疾病、膽囊疾病、高三酸甘油脂血症、腎功能不全
- **藥物交互作用**：資料庫查得 100 筆，以下為部分交互作用藥物，但皆未標示嚴重程度：Calcitriol、Pantoprazole、Glimepiride、Mesalazine、Doxycycline、Metformin、Omeprazole、Simvastatin 等。

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自模型分數，沒有臨床試驗、文獻或明確的機轉連結支持，證據等級為 L5。
- Raloxifene 的已知禁忌涵蓋多種血栓與心腦血管疾病，在缺乏療效證據下不宜貿然推進新適應症。

**若要推進需要：**
- 取得香港衛生署仿單的警語與禁忌症，完成安全性篩選
- 補充 Raloxifene 的作用機轉資料，並評估與十二指腸潰瘍的機轉關聯
- 進行系統性文獻與臨床試驗檢索，確認是否存在任何前臨床或臨床訊號
- 若有前臨床訊號，再評估劑量、給藥途徑與目標族群（尤其是有血栓風險者）

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Evista (raloxifene hydrochloride) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fcaaa6dc-74e8-4fb8-800c-5574bf0f8de9) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

