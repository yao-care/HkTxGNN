---
layout: default
title: Carbamazepine
parent: 僅模型預測 (L5)
nav_order: 157
evidence_level: L5
indication_count: 3
monitor_inn: "CARBAMAZEPINE"
predicted_indications: ["trigeminal nerve neoplasm", "beta-ketothiolase deficiency", "Rett syndrome, congenital variant"]
last_modified_at: 2026-11-24
description: "Carbamazepine：預測新適應症為三叉神經腫瘤 (trigeminal nerve neoplasm)（證據等級 L5）。香港藥劑製品註冊：6 張（有效 6 張）"
---

# Carbamazepine
{: .fs-9 }

證據等級: **L5** | 預測適應症: **3** 個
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

## Carbamazepine：鈉離子通道阻斷型抗癲癇藥 → 三叉神經腫瘤 (trigeminal nerve neoplasm)
{: .text-alpha }

## 一句話總結

Carbamazepine 是一種抗癲癇與神經痛藥物，在香港已有多張單一成分許可證上市。
TxGNN 模型預測它可能對**三叉神經腫瘤 (trigeminal nerve neoplasm)** 有效，但目前沒有臨床試驗，文獻也只是病例報告與三叉神經痛的綜述，並未直接研究以 carbamazepine 治療該腫瘤。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 三叉神經腫瘤 (trigeminal nerve neoplasm) |
| TxGNN 預測分數 | 1.0000 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 6 張／共 6 張） |
| 許可證數 | 6 張（有效 6 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Carbamazepine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Tegretol 在以電刺激及化學方式誘發癲癇發作的大鼠和小鼠中已顯示具有抗痙攣特性。其作用機轉似乎是減少多突觸反應及阻斷強直後增強作用。[…] Tegretol 的主要代謝物 carbamazepine-10,11-epoxide 具有抗痙攣活性，已於多種體內癲癇發作動物模型中獲得證實。」英文原文："Tegretol has demonstrated anticonvulsant properties in rats and mice with electrically and chemically induced seizures. It appears to act by reducing polysynaptic responses and blocking the post-tetanic potentiation. […] The principal metabolite of Tegretol, carbamazepine-10,11-epoxide, has anticonvulsant activity as demonstrated in several in vivo animal models of seizures."（[DailyMed: Tegretol (carbamazepine) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d409411-aa9f-4f3a-a52c-fbcb0c3ec053)，版本日期 2026-08-20；查閱日期 2026-11-19）。一般認為 carbamazepine 作用於鈉離子通道，可抑制神經異常放電，因此對神經痛有效。

三叉神經的腫瘤（如神經鞘瘤、腦膜瘤、淋巴瘤、皮樣囊腫）常以三叉神經痛為首發表現，病人因此可能被處方 carbamazepine。所以 carbamazepine 或許能緩解這類腫瘤引起的疼痛症狀。

但沒有證據顯示它對腫瘤本身有抗腫瘤作用。高分數較可能反映的是與三叉神經痛在語意與網絡上的接近，而非真正的抗腫瘤效果。多篇病例報告也顯示，在腫瘤引起的神經痛中，carbamazepine 常常效果不佳或逐漸失效，最終仍須手術處理腫瘤。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

下列文獻多為三叉神經痛或三叉神經腫瘤的病例報告，沒有研究直接評估 carbamazepine 對該腫瘤的療效。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [36824641](https://pubmed.ncbi.nlm.nih.gov/36824641/) | 2022 | Review | Acta Clin Croat | 三叉神經痛的治療選項，可由血管壓迫或腫瘤引起 |
| [17997704](https://pubmed.ncbi.nlm.nih.gov/17997704/) | 2007 | Review | Expert Rev Neurother | 三叉神經痛的藥物與手術治療總覽 |
| [30741017](https://pubmed.ncbi.nlm.nih.gov/30741017/) | 2023 | Case report | Br J Neurosurg | 三叉神經原發性淋巴瘤，carbamazepine 無法改善症狀 |
| [25433061](https://pubmed.ncbi.nlm.nih.gov/25433061/) | 2014 | Case report | No Shinkei Geka | 小腦橋腦角脂肪瘤致三叉神經痛，carbamazepine 因副作用無法有效控制疼痛 |
| [15235745](https://pubmed.ncbi.nlm.nih.gov/15235745/) | 2004 | Case report | Arq Neuropsiquiatr | Meckel 腔原發性黑色素瘤，carbamazepine 無法緩解疼痛 |
| [25142539](https://pubmed.ncbi.nlm.nih.gov/25142539/) | 2014 | Case report | Rinsho Shinkeigaku | 沿三叉神經擴散的惡性淋巴瘤，初期服藥有改善，之後無效 |
| [33989821](https://pubmed.ncbi.nlm.nih.gov/33989821/) | 2021 | Case report | World Neurosurg | 岩斜區腦膜瘤引起三叉神經痛，以手術切除 |
| [12590697](https://pubmed.ncbi.nlm.nih.gov/12590697/) | 2003 | Case report | Neurosurgery | 三叉神經類肉瘤肉芽腫，影像上類似神經鞘瘤 |
| [3181365](https://pubmed.ncbi.nlm.nih.gov/3181365/) | 1988 | 動物實驗 | Exp Neurol | 靜脈注射 carbamazepine 可抑制大鼠實驗性神經瘤的自發放電 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-40924 | APO-CARBAMAZEPINE TAB 200MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-44773 | TEGRETOL CR 200 TAB 200MG | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-35117 | TEGRETOL SYRUP 2% | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-40975 | TAVER TAB 200MG | 單一成分 | STAR MEDICAL SUPPLIES LTD | 有效 |
| HK-35635 | CARZEPIN TAB 200MG | 單一成分 | HOVID LIMITED | 有效 |

上表列出其中 5 張（共 6 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-carbamazepine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Carbamazepine 在資料中有 6 項註冊，其中 6 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | carbamazepine | 6 |
| 註冊證持有商 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 3 |
| 註冊證持有商 | HIND WING CO LTD | 1 |
| 註冊證持有商 | STAR MEDICAL SUPPLIES LTD | 1 |
| 註冊證持有商 | HOVID LIMITED | 1 |
| 製劑類別 | 單一成分 | 6 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 6 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-carbamazepine-1 -->

## 安全性考量

- **藥物交互作用**：已查詢到 100 筆交互作用紀錄，以下為部分例子。
  - 重度：Clarithromycin、Eliglustat
  - 中度：Doxycycline、Hydrocortisone、Dexamethasone、Bupropion、Aprepitant、Morphine、Metronidazole、Cimetidine 等

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗或文獻直接研究 carbamazepine 對三叉神經腫瘤本身的作用，證據等級為 L5。
- 它最多只能緩解腫瘤引起的神經痛症狀，高預測分數很可能反映與三叉神經痛的語意接近，而非抗腫瘤機轉。

**若要推進需要：**
- 釐清臨床目標：是症狀控制（神經痛），還是抑制腫瘤。
- 若目標是抗腫瘤，需有前臨床證據（如細胞或動物模型）。
- 取得詳細作用機轉資料與香港仿單的警語和禁忌症。
- 若僅用於症狀控制，應與既有的三叉神經痛適應症區分，不視為新的藥物再利用。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Tegretol (carbamazepine) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d409411-aa9f-4f3a-a52c-fbcb0c3ec053) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 6 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

