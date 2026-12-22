---
layout: default
title: Articaine Hydrochloride
parent: 僅模型預測 (L5)
nav_order: 85
evidence_level: L5
indication_count: 4
drugbank_id: DB09009
monitor_inn: "Articaine"
predicted_indications: ["gout", "exostosis", "allergic asthma", "intrinsic asthma"]
last_modified_at: 2026-12-22
description: "Articaine Hydrochloride：預測新適應症為痛風 (gout)（證據等級 L5）。香港藥劑製品註冊：5 張（有效 5 張）"
---

# Articaine Hydrochloride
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

## Articaine Hydrochloride: 痛風 (gout)
{: .text-alpha }

## 一句話總結

Articaine Hydrochloride 是醯胺類局部麻醉藥，作用於電壓門控鈉離子通道。
TxGNN 模型預測它可能對**痛風 (gout)** 有效，但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅屬模型的計算預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 痛風 (gout) |
| TxGNN 預測分數 | 0.9958 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 5 張／共 5 張） |
| 許可證數 | 5 張（有效 5 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Articaine Hydrochloride 作用機轉（非官方翻譯）：「鈉離子通道 α 次單元阻斷劑」。英文原文："Sodium channel alpha subunit blocker"（[ChEMBL CHEMBL1200819 (articaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200819)，CC BY-SA 3.0；查閱日期 2026-12-22）。依一般藥理知識，articaine 屬醯胺類局部麻醉藥，透過阻斷電壓門控鈉離子通道產生局部麻醉作用。

作用機轉已連同出處引用於上文（[ChEMBL](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200819)）。因此，0.9958 的高分僅代表模型的計算結果，在本報告彙整的資料中找不到生物學或臨床上的佐證，這個關聯也可能是模型運算的假象。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

香港共有 5 張有效許可證，皆為含 articaine 的複方製劑，目前沒有單方製劑的許可證。以下僅列出品名與廠商，供辨識市場上的產品：

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-52816 | UBISTESIN FORTE INJ | 複方 | HENRY SCHEIN HONG KONG LIMITED | 有效 |
| HK-52817 | UBISTESIN INJ | 複方 | HENRY SCHEIN HONG KONG LIMITED | 有效 |
| HK-56807 | POSICAINE 200 INJ | 複方 | GOWIN DEVELOPMENT LIMITED | 有效 |
| HK-56808 | POSICAINE 100 INJ | 複方 | GOWIN DEVELOPMENT LIMITED | 有效 |
| HK-58946 | SEPTANEST WITH ADRENALINE INJ 1/100,000 | 複方 | HORSELEY CO LTD | 有效 |

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 本預測沒有任何臨床試驗或文獻支持，作用機轉與痛風病理之間也沒有合理的連結，證據等級為 L5。
- 在現有資料下，不建議投入資源推進此適應症。

**若要推進需要：**
- 取得完整的作用機轉資料（如 DrugBank），並重新評估與痛風發炎或尿酸途徑的可能連結
- 進行針對痛風的前臨床研究（如尿酸鹽結晶誘發發炎模型），確認是否有任何生物學訊號
- 取得香港衛生署仿單的警語與禁忌資料，完成安全性篩選
- 評估給藥途徑的相容性：articaine 主要為注射型局部麻醉劑，與痛風的全身性治療需求是否相符，尚待釐清

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1200819 (articaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200819) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1200819 (articaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200819) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1200819 (articaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200819) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1200819 (articaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200819) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

