---
layout: default
title: Palonosetron
parent: 中證據等級 (L3-L4)
nav_order: 661
evidence_level: L4
indication_count: 4
last_modified_at: 2026-11-24
description: "Palonosetron：預測新適應症為偏頭痛 (Migraine Disorder)（證據等級 L4）。原適應症：香港許可證資料未載明核准適應症"
monitor_inn: "PALONOSETRON"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "atrophoderma vermiculata", "ulerythema ophryogenesis"]
---

# Palonosetron
{: .fs-9 }

證據等級: **L4** | 預測適應症: **4** 個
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

## Palonosetron：從化療相關噁心嘔吐到偏頭痛（模型預測，不建議推進）
{: .text-alpha }

## 一句話總結

Palonosetron 是 5-HT3 受體拮抗劑，在香港已上市，通常用於預防噁心嘔吐。
TxGNN 模型預測它可能對**偏頭痛 (Migraine Disorder)** 有效，但目前**沒有臨床試驗**，僅有 **1 篇個案報告**，而且該報告指出 palonosetron 反而會**誘發**偏頭痛型頭痛。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證資料未載明核准適應症 |
| 預測新適應症 | 偏頭痛 (Migraine Disorder) |
| TxGNN 預測分數 | 0.9974 |
| 證據等級 | L4 |
| 香港上市 | 上市中（有效許可證 6 張／共 6 張） |
| 許可證數 | 6 張（有效 6 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Palonosetron 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Palonosetron 是一種 5-HT 3 受體拮抗劑，對此受體具有強結合親和力，對其他受體則幾乎或完全不具親和力。癌症化學治療可能伴隨高發生率的噁心及嘔吐，尤其是使用某些藥物（例如 cisplatin）時。」英文原文："Palonosetron is a 5-HT 3 receptor antagonist with a strong binding affinity for this receptor and little or no affinity for other receptors. Cancer chemotherapy may be associated with a high incidence of nausea and vomiting, particularly when certain agents, such as cisplatin, are used."（[DailyMed: Posfrea (palonosetron) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=13a201ba-c86d-48c5-a0e1-a3e0b4e6a2a7)，版本日期 2025-04-29；查閱日期 2026-11-19）。已知 palonosetron 屬於 5-HT3 受體拮抗劑，而血清素訊號傳遞與偏頭痛有關，因此理論上存在一定的關聯。

不過，唯一檢索到的臨床證據是一篇個案報告，描述的是 palonosetron **誘發**偏頭痛型頭痛。這是指向反方向的安全性訊號，並不支持治療用途。

TxGNN 模型（深度學習）給出的高分（0.9974）可能反映模型從相關疾病之間學到的相似性，並非生物學證據，也無臨床資料佐證。其他預測的適應症（如腦幹先兆偏頭痛、蠕蟲狀皮膚萎縮、眉部毛囊萎縮性紅斑）同樣缺乏機轉依據與研究證據，多半是模型學到的疾病相似性所造成的假象。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [21132477](https://pubmed.ncbi.nlm.nih.gov/21132477/) | 2011 | 個案報告 | Can J Anaesth | Palonosetron 誘發偏頭痛型頭痛（無摘要，依標題判讀） |

另有一篇 2026 年的綜述（[42748473](https://pubmed.ncbi.nlm.nih.gov/42748473/)，Eur Heart J Cardiovasc Pharmacother）探討止吐藥相關的 QT 延長，屬於心臟安全性議題，並非偏頭痛療效證據，僅供參考。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-62549 | ALOXI CAPSULES 500MCG | 單一成分 | FOSUN INDUSTRIAL CO., LIMITED | 有效 |
| HK-67549 | PALSET SOLUTION FOR INJECTION 0.25MG/5ML | 單一成分 | JACOBSON MARKETING LIMITED | 有效 |
| HK-62573 | ALOXI SOLUTION FOR INJECTION 0.075MG/1.5ML | 單一成分 | FOSUN INDUSTRIAL CO., LIMITED | 有效 |
| HK-57102 | ALOXI SOLN FOR INJ 50MCG/ML | 單一成分 | FOSUN INDUSTRIAL CO., LIMITED | 有效 |
| HK-67828 | AKYNZEO CONCENTRATE FOR SOLUTION FOR INFUSION 235MG/0.25MG IN 20ML | 複方 | FOSUN INDUSTRIAL CO., LIMITED | 有效 |

上表列出其中 5 張（共 6 張）。

<!-- licenses:end -->

上表未列的另有 HK-65260（AKYNZEO CAPSULES 300MG/0.5MG，複方）。

<!-- review:begin hk-lic-20261201s-palonosetron-1 -->

> **查核更正（2026-12-01）**：原文為「另有 HK-65260（AKYNZEO CAPSULES 300MG/0.5MG），共 6 張有效許可證。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-palonosetron-1 -->

---

<!-- review:begin hk-lf-20261225-palonosetron-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Palonosetron 在資料中有 6 項註冊，其中 6 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | palonosetron (as hydrochloride) | 4 |
| 有效成分組合（註冊名單原文） | fosnetupitant (as chloride hydrochloride); palonosetron (as hydrochloride) | 1 |
| 有效成分組合（註冊名單原文） | netupitant; palonosetron (as hydrochloride) | 1 |
| 註冊證持有商 | FOSUN INDUSTRIAL CO., LIMITED | 5 |
| 註冊證持有商 | JACOBSON MARKETING LIMITED | 1 |
| 製劑類別 | 單一成分 | 4 |
| 製劑類別 | 複方 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 6 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-palonosetron-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共查得 100 筆交互作用，其中多項為重大（Major）等級，主要包括：
  - 鴉片類／止痛藥：Fentanyl、Alfentanil、Tramadol、Dextromethorphan
  - 血清素相關藥物：Sumatriptan、Almotriptan、Amitriptyline
  - 可能影響心律（QT）的藥物：Amiodarone、Amisulpride、Anagrelide
- **頭痛誘發訊號**：有個案報告指出 palonosetron 可能誘發偏頭痛型頭痛，用於偏頭痛患者需特別留意。
- **心臟安全性**：近期綜述指出止吐藥類別有 QT 延長風險，對有長 QT 症候群的患者需謹慎評估。

其餘警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 偏頭痛預測僅來自 TxGNN 模型（深度學習），分數可能反映模型學到的相關疾病之間的相似性，並非生物學證據；目前無臨床試驗支持，且唯一的文獻證據顯示該藥可能誘發偏頭痛，與預期療效方向相反。
- 其餘預測適應症缺乏機轉依據與研究資料，不具備推進條件。

**若要推進需要：**
- 補齊 palonosetron 的作用機轉資料，釐清與偏頭痛的實質關聯
- 取得香港仿單的警語、禁忌症與核准適應症
- 系統性檢視 5-HT3 拮抗劑與頭痛／偏頭痛的臨床與藥物安全資料
- 若仍要探索，應先進行前臨床或小規模探索性研究，並建立頭痛誘發與 QT 延長的監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Posfrea (palonosetron) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=13a201ba-c86d-48c5-a0e1-a3e0b4e6a2a7) |
| 2026-12-01 | 「另有 HK-65260，共 6 張有效」→「上表未列的另有 HK-65260」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 6 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

