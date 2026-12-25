---
layout: default
title: Tropisetron
parent: 僅模型預測 (L5)
nav_order: 914
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Tropisetron：預測新適應症為偏頭痛 (Migraine Disorder)（證據等級 L5）。原適應症：化療後噁心與嘔吐"
monitor_inn: "TROPISETRON"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "atrophoderma vermiculata", "ulerythema ophryogenesis"]
---

# Tropisetron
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

## Tropisetron：從化療引起的噁心嘔吐到偏頭痛
{: .text-alpha }

## 一句話總結

Tropisetron 是 5-HT3 受體拮抗劑，原本作為止吐藥，用於治療化療後的噁心與嘔吐。
TxGNN 模型預測它可能對**偏頭痛 (Migraine Disorder)** 有效，
但目前**沒有臨床試驗**，僅有 **3 篇**機轉與藥理層面的文獻，屬於早期研究假說。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 化療後噁心與嘔吐（香港許可證未載明適應症，此為藥理資料庫所述的臨床用途） |
| 預測新適應症 | 偏頭痛 (Migraine Disorder) |
| TxGNN 預測分數 | 0.9984 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

Tropisetron 是 5-HT3 受體拮抗劑，同時也是 α7 菸鹼型受體的部分促效劑。藥理資料也顯示它會作用於 5-HT4 受體與甘胺酸受體（GLRA1、GLRA2、GLRB）。血清素訊號與偏頭痛的病理機轉有關，包括三叉神經血管系統的活化與腦膜血管擴張，因此阻斷 5-HT3 在機轉上有一定合理性。

目前的支持文獻主要是 5-HT3 拮抗劑的藥理學回顧，以及一篇與抗偏頭痛藥物比較的非臨床研究。另有貓的腦膜中動脈研究顯示 5-HT 可誘發血管擴張，支持血清素參與偏頭痛的機轉，但並未直接證明 tropisetron 的作用。

必須強調，**沒有任何臨床試驗**在偏頭痛患者中測試過 tropisetron。0.9984 的 TxGNN 模型（深度學習）分數只是計算預測，不能取代臨床證據。

其他預測適應症（腦幹先兆偏頭痛）屬於偏頭痛的亞型，只能從一般血清素假說推論。至於蠕蟲狀皮膚萎縮 (atrophoderma vermiculata) 與眉部毛囊萎縮性紅斑 (ulerythema ophryogenesis)，並無合理的機轉依據；這些分數來自 TxGNN 模型（深度學習），可能只反映模型學到的相關疾病之間的相似性，並非生物學證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [7959407](https://pubmed.ncbi.nlm.nih.gov/7959407/) | 1994 | Review | Nihon Yakurigaku Zasshi | 回顧 5-HT3 受體拮抗劑（含 tropisetron）的藥理特性 |
| [8832453](https://pubmed.ncbi.nlm.nih.gov/8832453/) | 1996 | Review | J Clin Anesth | 回顧血清素與其受體在麻醉相關藥理中的角色 |
| [12924226](https://pubmed.ncbi.nlm.nih.gov/12924226/) | 2003 | Review | Eksp Klin Farmakol | 比較 tropoxin 與其他抗偏頭痛藥物對腦血管血清素反應的影響（非臨床） |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-61647 | SETROVEL SOLUTION FOR INJECTION 5MG/5ML | 單一成分 | HEALTHCARE PHARMASCIENCE LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-tropisetron-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Tropisetron 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | tropisetron (as hydrochloride) | 1 |
| 註冊證持有商 | HEALTHCARE PHARMASCIENCE LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-tropisetron-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 偏頭痛適應症僅有計算預測與非臨床、藥理層面的間接證據，缺乏任何人體臨床資料，證據等級為 L4。
- 作用機轉與安全性資料（含仿單警語與禁忌）尚不完整，現階段不宜推進，可列為研究假說。

**若要推進需要：**
- 取得香港衛生署仿單，確認核准適應症、警語與禁忌症
- 補齊完整的作用機轉資料（如 DrugBank）
- 針對偏頭痛進行 5-HT3 拮抗劑的文獻回顧，並評估是否有臨床前或小型探索性試驗的依據
- 評估給藥途徑的相容性（目前香港僅有注射劑型，偏頭痛慢性或預防用藥可能需要口服劑型）
- 暫不建議投入皮膚科預測適應症（萎縮性蠕蟲狀皮膚病、眉部紅斑角化症）

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

