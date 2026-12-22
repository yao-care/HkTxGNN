---
layout: default
title: Ethambutol Hydrochloride
parent: 僅模型預測 (L5)
nav_order: 411
evidence_level: L5
indication_count: 5
drugbank_id: DB00330
monitor_inn: "Ethambutol"
predicted_indications: ["epiglottitis", "laryngitis", "meningococcal infection", "peritonitis", "infectious otitis media"]
last_modified_at: 2026-12-22
description: "Ethambutol Hydrochloride：預測新適應症為會厭炎 (epiglottitis)（證據等級 L5）。香港藥劑製品註冊：4 張（有效 4 張）"
---

# Ethambutol Hydrochloride
{: .fs-9 }

證據等級: **L5** | 預測適應症: **5** 個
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

## Ethambutol Hydrochloride: 會厭炎 (epiglottitis)
{: .text-alpha }

## 一句話總結

Ethambutol Hydrochloride 是一種抗結核藥物。
TxGNN 模型預測它可能對**會厭炎 (epiglottitis)** 有效，
目前**沒有臨床試驗**，僅有 **1 篇文獻**（喉結核病例分析，其中提及會厭受累）與此方向相關。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 會厭炎 (epiglottitis) |
| TxGNN 預測分數 | 0.9990 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效 4 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Ethambutol Hydrochloride 作用機轉（非官方翻譯）：「阿拉伯糖基轉移酶 A 抑制劑」。英文原文："Arabinosyltransferase A inhibitor"（[ChEMBL CHEMBL3140361 (ethambutol hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3140361)，CC BY-SA 3.0；查閱日期 2026-12-22）。根據已知資訊，Ethambutol 屬於抗結核藥物，常與 isoniazid、rifampicin 等併用於結核病治療。

唯一的相關文獻是一項 1989 年針對 41 例喉結核的描述性分析。其中喉部受累部位依序為真聲帶、會厭、假聲帶等，患者多接受 isoniazid、rifampicin、ethambutol 等藥物治療。這顯示會厭可能因結核感染而受累，但該研究探討的是**喉結核**，並非一般感染性會厭炎，也無法單獨證明 ethambutol 對會厭炎本身的療效。

因此，這個預測的合理性主要來自「結核感染波及會厭」這一間接關聯，仍屬推測，需進一步驗證。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [2806495](https://pubmed.ncbi.nlm.nih.gov/2806495/) | 1989 | 病例分析 | The European respiratory journal | 41 例喉結核，所有病例均有現存或既往肺結核；受累部位依序為真聲帶、會厭、假聲帶等；患者多接受 isoniazid、rifampicin、ethambutol 等治療 |

此文獻研究的是喉結核，並非直接針對會厭炎本身的研究。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-50311 | EMB-FATOL TAB 400MG | 單一成分 | MEKIM LTD | 有效 |
| HK-50312 | EMB-FATOL TAB 100MG | 單一成分 | MEKIM LTD | 有效 |
| HK-60915 | LAMBUTOL TAB 400MG | 單一成分 | ATLANTIC PHARMACEUTICAL LIMITED | 有效 |
| HK-67534 | TAMBUTOL TABLETS 400MG | 單一成分 | SB PHARMA LIMITED | 有效 |

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
目前沒有任何直接研究會厭炎的臨床試驗或文獻，僅有一篇喉結核的描述性研究間接提及會厭受累，證據等級為 L5（僅有模型預測）。此外，缺乏作用機轉與仿單安全性資料，暫不建議推進。

**若要推進需要：**
- 補充 ethambutol 的作用機轉資料，分析與會厭炎常見病原體（細菌感染）之間是否存在機轉關聯
- 取得香港仿單的警語、禁忌與藥物交互作用資料
- 檢索並評估直接針對會厭炎的臨床或文獻證據
- 釐清預測究竟指向結核性會厭病變，還是一般感染性會厭炎，以界定目標族群

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL3140361 (ethambutol hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3140361) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL3140361 (ethambutol hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3140361) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

