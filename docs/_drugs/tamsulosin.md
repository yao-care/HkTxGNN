---
layout: default
title: Tamsulosin
parent: 僅模型預測 (L5)
nav_order: 849
drugbank_id: DB00706
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Tamsulosin：預測新適應症為Ambras 型先天性全身性多毛症 (Ambras type hypertrichosis universalis congenita)（證據等級 L5）。原適應症：良性攝護腺增生 (Benign Prostatic Hyperplasia)"
monitor_inn: "Tamsulosin"
predicted_indications: ["Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "alopecia", "migraine with brainstem aura"]
---

# Tamsulosin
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

## Tamsulosin：從良性攝護腺增生到安布拉斯型全身性先天多毛症
{: .text-alpha }

## 一句話總結

Tamsulosin 是 alpha-1A/1D 腎上腺素受體拮抗劑，原本用於治療良性攝護腺增生 (BPH)。
TxGNN 模型預測它可能對 **Ambras 型先天性全身性多毛症 (Ambras type hypertrichosis universalis congenita)** 有效，但目前**沒有任何臨床試驗與直接相關文獻**支持，僅屬模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 良性攝護腺增生 (Benign Prostatic Hyperplasia) |
| 預測新適應症 | Ambras 型先天性全身性多毛症 (Ambras type hypertrichosis universalis congenita) |
| TxGNN 預測分數 | 1.0000 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 14 張／共 14 張） |
| 許可證數 | 14 張（有效 14 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Tamsulosin 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「與良性前列腺增生（BPH）相關之症狀與膀胱出口阻塞有關，膀胱出口阻塞包含兩個潛在成分：靜態及動態。靜態成分與前列腺體積增大有關，其部分原因為前列腺基質中平滑肌細胞增生。[…] Tamsulosin 為一種 alpha 1 腎上腺素受體阻斷劑，對人類前列腺中之 alpha 1 受體具選擇性。」英文原文："The symptoms associated with benign prostatic hyperplasia (BPH) are related to bladder outlet obstruction, which is comprised of two underlying components: static and dynamic. The static component is related to an increase in prostate size caused, in part, by a proliferation of smooth muscle cells in the prostatic stroma. […] Tamsulosin, an alpha 1 adrenoceptor blocking agent, exhibits selectivity for alpha 1 receptors in the human prostate."（[DailyMed: tamsulosin hydrochloride prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f6b6aeab-bedd-4254-8811-4f65cf8a351f)，版本日期 2026-11-12；查閱日期 2026-11-19）。已知 Tamsulosin 是 alpha-1A/1D 腎上腺素受體拮抗劑，透過放鬆攝護腺與膀胱頸平滑肌來改善 BPH 的排尿症狀。

Ambras 症候群是罕見的遺傳疾病，與 8q22 染色體重排影響 TRPS1 基因調控有關。與 alpha-1 腎上腺素阻斷之間，**目前沒有已知的機轉關聯**。該分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非生物學證據。

此外，藥物引起多毛症並非 Tamsulosin 已知的作用。整體而言，這項預測缺乏機轉與臨床支持，應視為假說生成階段的結果。

其他排名前列的預測（如多毛症、毛幹異常、少毛症、斑禿、禿髮等）同樣以毛髮相關疾病為主，同樣缺乏證據支持。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

針對首位預測（Ambras 型多毛症），目前無相關文獻。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-55161 | TAMSULO SUSTAINED-RELEASE CAP 0.2MG | 單一成分 | LAFARGE CO., LIMITED | 有效 |
| HK-65304 | PROSTAM PROLONGED-RELEASE TABLETS 0.4 MG | 單一成分 | HANG LUNG TRADING (H.K.) CO | 有效 |
| HK-68071 | TAMSULOSIN SANDOZ PROLONGED-RELEASE TABLETS 0.4MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-61598 | APO-TAMSULOSIN CR TABLETS 0.4MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-55731 | HARNAL D TAB 0.2MG | 單一成分 | ASTELLAS PHARMA HONG KONG COMPANY LIMITED | 有效 |

上表列出其中 5 張（共 14 張）。

<!-- licenses:end -->

香港含本藥成分的許可證包括與 dutasteride 的複方製劑（如 DUODART、UROVANCE 等），張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表。

<!-- review:begin hk-lic-20261201s-tamsulosin-1 -->

> **查核更正（2026-12-01）**：原文為「香港共有 14 張有效許可證，其中包含與 dutasteride 的複方製劑（如 DUODART、UROVANCE 等），均為有效狀態，無已註銷者。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-tamsulosin-1 -->

---

## 安全性考量

- **知識圖譜中記載的禁忌或需謹慎的疾病**：多系統萎縮症、姿勢性直立心搏過速症候群、姿勢性低血壓、肝臟疾病、膽囊疾病、陰莖異常勃起、術中虹膜鬆弛症候群 (IFIS)。這些來自知識圖譜，並非仿單內容。
- **藥物交互作用**：共查得 100 筆，其中較需注意的包括：
  - **嚴重 (Major)**：Clarithromycin
  - **中度 (Moderate)**：Bupropion、Aprepitant、Morphine、Cimetidine、Canagliflozin、Dapagliflozin、Empagliflozin、Miconazole、Clotrimazole 等
- 姿勢性低血壓與頭暈為已知不良反應，若用於其他族群需特別評估。

其餘警語與禁忌資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高，但沒有臨床試驗、直接文獻或機轉依據，證據等級僅為 L5。
- 目標疾病為先天性遺傳疾病，alpha-1 阻斷預期無法改變其病理。

**若要推進需要：**
- 補齊 Tamsulosin 的作用機轉資料，並釐清與 TRPS1 或毛囊生物學之間是否有任何合理關聯
- 進行系統性文獻回顧與前臨床（毛囊模型）研究，確認是否有訊號
- 取得香港衛生署仿單中的警語與禁忌資訊，完成安全性篩選
- 在投入資源前，與其他排名較高且更具生物學合理性的候選適應症一併重新評估

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: tamsulosin hydrochloride prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f6b6aeab-bedd-4254-8811-4f65cf8a351f) |
| 2026-12-01 | 「14 張有效…均有效、無註銷」→ 複方說明保留＋指向表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

