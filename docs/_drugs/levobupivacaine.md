---
layout: default
title: Levobupivacaine
parent: 僅模型預測 (L5)
nav_order: 523
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Levobupivacaine：預測新適應症為胃十二指腸炎 (Gastroduodenitis)（證據等級 L5）。原適應症：資料未記載"
monitor_inn: "LEVOBUPIVACAINE"
predicted_indications: ["gastroduodenitis"]
---

# Levobupivacaine
{: .fs-9 }

證據等級: **L5** | 預測適應症: **1** 個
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

## Levobupivacaine：從局部麻醉到胃十二指腸炎
{: .text-alpha }

## 一句話總結

Levobupivacaine 是長效醯胺類局部麻醉藥，目前在香港已核准上市，但本次整理的資料中沒有記載核准適應症。
TxGNN 模型預測它可能對**胃十二指腸炎 (Gastroduodenitis)** 有效，但目前**沒有任何臨床試驗或文獻**支持，僅為模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 資料未記載（香港許可證未列適應症文字） |
| 預測新適應症 | 胃十二指腸炎 (Gastroduodenitis) |
| TxGNN 預測分數 | 0.9909 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Levobupivacaine 作用機轉（非官方翻譯）：「第 IV 型鈉離子通道蛋白 α 次單元阻斷劑」。英文原文："Sodium channel protein type IV alpha subunit blocker"（[ChEMBL CHEMBL1200749 (levobupivacaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200749)，CC BY-SA 3.0；查閱日期 2026-12-01）。根據已知資訊，Levobupivacaine 是長效醯胺類局部麻醉藥，一般認為其作用是阻斷電壓門控鈉通道，但本次資料中未收錄正式的 MOA，也沒有可確認的原適應症。

一個可能但尚未驗證的推論是：鈉通道阻斷或許能降低上消化道黏膜的內臟痛覺訊號傳遞，或神經源性發炎。不過，沒有任何證據顯示它在胃十二指腸炎中有用，無論是全身或局部給藥。

需要注意的是，此預測分數雖高，但來自 TxGNN 模型（深度學習），可能反映的是模型從相關疾病之間學到的相似性，而非生物學證據。給藥途徑相容性也尚未評估。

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
| HK-67067 | LEVOBUPIVACAINE KABI SOLUTION FOR INJECTION/INFUSION 50MG/10ML | 單一成分 | FRESENIUS KABI HONG KONG LIMITED | 有效 |
| HK-67344 | LEVOBUPIVACAINE SOLUTION FOR INJECTION OR INFUSION 50MG/10ML | 單一成分 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |
| HK-67066 | LEVOBUPIVACAINE KABI SOLUTION FOR INJECTION/INFUSION 25MG/10ML | 單一成分 | FRESENIUS KABI HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

---

## 安全性考量

- **知識圖譜標示的潛在禁忌疾病**（來自 TxGNN 知識圖譜的藥物－疾病關聯，並非仿單內容）：腎臟疾病、輸尿管積膿、肝臟疾病、膽囊疾病、重症肌無力（含成人型）、神經肌肉接合部疾病、丁醯膽鹼酯酶缺乏症、心血管疾病、心臟疾病。
- **藥物交互作用**：共記錄 62 筆。主要的中度交互作用包括 Aprepitant、Cimetidine、Clarithromycin、Obeticholic acid、Miconazole、Clotrimazole、Cobicistat、Deferasirox、Ticlopidine、Fostamatinib、Thiabendazole、Primaquine，以及其他局部麻醉藥（Lidocaine、Benzocaine、Cocaine）。輕度者如 Dexamethasone、Omeprazole、Hyaluronidase、Albendazole。

其餘警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 這個預測只有模型分數支持，沒有任何臨床試驗或文獻，證據等級為 L5。
- 原適應症與作用機轉資料都缺漏，無法建立機轉上的合理連結，而且知識圖譜顯示多項潛在禁忌疾病，交互作用也多。

**若要推進需要：**
- 取得香港仿單（核准適應症、警語、禁忌症）
- 補齊 DrugBank 的作用機轉資料
- 檢索局部麻醉藥或鈉通道阻斷劑用於胃十二指腸炎或上消化道疼痛的文獻與試驗
- 評估給藥途徑是否與目標適應症相容（目前許可證均為注射/輸注劑型）
- 進行前臨床或機轉研究，排除預測僅反映 TxGNN 模型（深度學習）從相關疾病學到的相似性、而非生物學證據的可能

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1200749 (levobupivacaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200749) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

