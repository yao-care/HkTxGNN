---
layout: default
title: Peppermint Oil
parent: 僅模型預測 (L5)
nav_order: 680
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Peppermint Oil：預測新適應症為痲瘋病 (Leprosy)（證據等級 L5）。原適應症：資料未載明"
monitor_inn: "Peppermint oil"
predicted_indications: ["leprosy", "pneumocystosis", "coronary artery disease", "myocardial ischemia", "echinococcus granulosus infectious disease", "polyp of vocal cord", "uterine polyp", "polyp of middle ear", "cardiovascular disease", "polyp of frontal sinus"]
---

# Peppermint Oil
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

## Peppermint oil：從（原適應症未載明）到 痲瘋病（Leprosy）
{: .text-alpha }

## 一句話總結

Peppermint oil（薄荷油）在香港的註冊張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表，但本報告所彙整的資料中未載明其核准適應症。
TxGNN 模型預測分數最高的新適應症是**痲瘋病 (Leprosy)**，但目前**沒有任何臨床試驗或文獻**支持，僅為模型預測。
相對而言，排名第 9 的**心血管疾病**有 **1 個臨床試驗**和 **2 篇相關文獻**，是證據最多的方向，但仍屬間接證據。

<!-- review:begin hk-lic-20261201s-peppermint_oil-1 -->

> **查核更正（2026-12-01）**：原文為「在香港已有 2 張有效許可證，」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-peppermint_oil-1 -->

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 資料未載明（香港許可證的核准適應症欄位為空） |
| 預測新適應症 | 痲瘋病 (Leprosy)（排名第 1） |
| TxGNN 預測分數 | 0.9980 |
| 證據等級 | L5（僅有模型預測） |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。薄荷油的一般特性包括體外抗菌活性，但本次資料中沒有任何針對麻風分枝桿菌 (*Mycobacterium leprae*) 的證據，因此無法在機轉上支持這項預測。

TxGNN 模型（深度學習）給出的分數雖高（0.9980），但沒有試驗與文獻佐證。排名前 10 的預測中，許多項目（如各類息肉：聲帶、子宮、中耳、額竇）的高分來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據。

相較之下，**心血管疾病**（排名第 9，分數 0.9913）的機轉較為可信：薄荷醇可能透過鈣離子通道調節產生血管舒張，且有研究顯示胃部冷刺激與薄荷醇可增加心臟副交感神經活性。不過這些屬於間接證據，並非針對心血管疾病事件的直接證明。

---

## 臨床試驗證據

痲瘋病（排名第 1）目前無相關臨床試驗登記。

以下為證據最多的預測方向「心血管疾病」的臨床試驗：

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT05561543](https://clinicaltrials.gov/study/NCT05561543) | NA | 完成 | 40 | 評估口服薄荷油對輕中度高血壓患者心血管代謝指標的影響；族群為風險因子人群，非心血管疾病終點，資料中未提供結果 |

---

## 文獻證據

痲瘋病（排名第 1）目前無相關文獻。

以下為「心血管疾病」方向中與薄荷油直接相關的文獻：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [42024666](https://pubmed.ncbi.nlm.nih.gov/42024666/) | 2026 | 安慰劑對照隨機試驗 | PloS one | 探討每日兩次補充薄荷油對高血壓前期及第 1 期高血壓患者心血管代謝指標的影響（摘要未提供完整結果） |
| [40333716](https://pubmed.ncbi.nlm.nih.gov/40333716/) | 2025 | 試驗計畫書 | PloS one | 上述隨機對照試驗的研究計畫書 |
| [30070742](https://pubmed.ncbi.nlm.nih.gov/30070742/) | 2018 | 生理學研究 | Experimental physiology | 健康受試者中，胃部冷刺激與薄荷醇可增加心臟副交感神經活性 |

其餘檢索到的文獻多為與薄荷油療效無關的製劑學研究、呼氣分析方法或新聞綜述，未予列入。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-20358 | COLPERMIN CAP, ENTERIC COATED | 單一成分 | ASSOCIATED MEDICAL SUPPLIES CO LTD | 有效 |
| HK-03206 | ALCOHOL DE MENTHE DE RICQLES | 複方 | THE INTERNATIONAL MEDICAL COMPANY LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-peppermint_oil-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Peppermint Oil 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | peppermint oil | 1 |
| 有效成分組合（註冊名單原文） | alcohol; peppermint oil | 1 |
| 註冊證持有商 | ASSOCIATED MEDICAL SUPPLIES CO LTD | 1 |
| 註冊證持有商 | THE INTERNATIONAL MEDICAL COMPANY LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-peppermint_oil-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 排名第 1 的痲瘋病預測僅有模型分數，沒有任何臨床或文獻證據，也無可信的機轉支持，證據等級為 L5。
- 證據最多的心血管疾病方向僅有 1 個小型（n=40）、非分期的完成試驗，且針對高血壓風險族群，屬間接證據，目前適合作為研究問題而非直接推進。

**若要推進需要：**
- 取得香港許可證的核准適應症與劑型，確認原適應症
- 補充薄荷油的作用機轉資料（MOA）
- 取得 NCT05561543 與 PMID 42024666 的完整結果，判斷血壓與心血管代謝指標的實際改善幅度
- 取得原廠仿單中的警語與禁忌症，完成安全性篩選
- 若考慮痲瘋病等感染性疾病，需先有體外或前臨床研究提供基本證據

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「已有 2 張有效許可證」→ 指向快速總覽與許可證表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

