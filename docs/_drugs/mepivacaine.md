---
layout: default
title: Mepivacaine
parent: 僅模型預測 (L5)
nav_order: 562
drugbank_id: DB00961
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Mepivacaine：預測新適應症為胃十二指腸炎 (Gastroduodenitis)（證據等級 L5）。原適應症：目前許可證資料未載明核准適應症"
monitor_inn: "Mepivacaine"
predicted_indications: ["gastroduodenitis", "peptic ulcer disease"]
---

# Mepivacaine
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

## Mepivacaine：從局部麻醉到胃十二指腸炎
{: .text-alpha }

## 一句話總結

Mepivacaine 是醯胺類局部麻醉藥，在香港以注射劑型上市。
TxGNN 模型預測它可能對**胃十二指腸炎 (Gastroduodenitis)** 有效，
但目前**沒有任何臨床試驗或相關文獻**支持，僅屬於模型的計算推論。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 目前許可證資料未載明核准適應症 |
| 預測新適應症 | 胃十二指腸炎 (Gastroduodenitis) |
| TxGNN 預測分數 | 0.9949 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Mepivacaine 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「局部麻醉劑阻斷神經衝動的產生及傳導，推測係藉由提高神經電興奮的閾值、減緩神經衝動的傳播，以及降低動作電位的上升速率。一般而言，麻醉的進展與受影響神經纖維的直徑、髓鞘化程度及傳導速度有關。」英文原文："Local anesthetics block the generation and the conduction of nerve impulses, presumably by increasing the threshold for electrical excitation in the nerve, by slowing the propagation of the nerve impulse, and by reducing the rate of rise of the action potential. In general, the progression of anesthesia is related to the diameter, myelination, and conduction velocity of affected nerve fibers."（[DailyMed: Polocaine-Mpf (mepivacaine hydrochloride) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a27d0815-ae6b-4a21-a8f5-564c01e83814)，版本日期 2022-10-01；查閱日期 2026-11-19）。根據已知資訊，Mepivacaine 屬於醯胺類局部麻醉藥，一般認為是透過阻斷電壓門控鈉離子通道來抑制神經傳導。

在機轉上，一個可能但尚未驗證的連結是：阻斷鈉離子通道可能減少胃十二指腸黏膜的傳入痛覺訊號，達到止痛效果。但沒有證據顯示它能治療發炎本身或其成因（例如幽門螺旋桿菌感染、胃酸相關損傷）。

因此，這個預測目前只能視為計算層面的假說，無法由機轉資料進一步佐證。

另外，模型也預測它可能對**消化性潰瘍 (Peptic Ulcer Disease)**（分數 0.9941）有效。但同樣沒有臨床試驗；唯一檢索到的文獻是另一種藥物（lofexidine）的動物安全藥理研究，與 Mepivacaine 無關，不視為支持證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-21454 | SCANDONEST 3% PLAIN INJ | 單一成分 | HORSELEY CO LTD | 有效 |
| HK-25907 | MEPIVASTESIN INJ (CARTRIDGE) 3% | 單一成分 | HENRY SCHEIN HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-mepivacaine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Mepivacaine 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | mepivacaine hydrochloride | 2 |
| 註冊證持有商 | HORSELEY CO LTD | 1 |
| 註冊證持有商 | HENRY SCHEIN HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-mepivacaine-1 -->

## 安全性考量

- **知識圖譜標示的潛在禁忌疾病**（來自 TxGNN 知識圖譜的藥物－疾病禁忌關聯，並非仿單內容）：腎臟疾病、輸尿管積膿、肝臟疾病、膽囊疾病、重症肌無力（含成人型）、神經肌肉接合部疾病、丁醯膽鹼酯酶缺乏症、心血管疾病、心臟疾病。
- **藥物交互作用**：共查得 11 項，皆為中度或輕度。
  - 中度（10 項）：脂質體嗎啡、外用 Lidocaine、外用 Benzocaine、眼用 Lidocaine、外用及鼻用 Cocaine、眼用 Tetracaine、眼用 Oxybuprocaine、外用 Cinchocaine、外用 Tetracaine。
  - 輕度（1 項）：Hyaluronidase。
  - 主要為與其他局部麻醉藥併用的疊加效應。

其餘警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 證據等級僅為 L5，只有 TxGNN 的高預測分數，沒有臨床試驗或相關文獻。
- 機轉只是推測，而且即使有效，也可能僅限於止痛，而不是治療胃十二指腸炎或潰瘍。

**若要推進需要：**
- 取得 Mepivacaine 的作用機轉資料，並釐清其與胃腸黏膜疾病的機轉關聯。
- 進行系統性文獻檢索，確認是否有 Mepivacaine 用於上消化道疾病的研究。
- 評估給藥途徑的可行性（目前香港僅有注射劑型，是否適用於胃腸道疾病尚未確認）。
- 取得香港仿單的警語、禁忌與核准適應症，完成安全性初篩。
- 若後續找到支持證據，再考慮設計前臨床或探索性臨床研究。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Polocaine-Mpf (mepivacaine hydrochloride) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a27d0815-ae6b-4a21-a8f5-564c01e83814) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

