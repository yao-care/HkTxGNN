---
layout: default
title: Silver
parent: 僅模型預測 (L5)
nav_order: 814
drugbank_id: DB12965
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Silver"
predicted_indications: ["bone Paget disease"]
description: "Silver：預測新適應症為骨 Paget 氏病 (bone Paget disease)（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Silver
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

## Silver: 骨 Paget 氏病 (bone Paget disease)
{: .text-alpha }

## 一句話總結

Silver（銀）在香港以「AVOCA CAUSTIC PENCILS」（腐蝕棒）形式登記，屬外用腐蝕類製劑。
TxGNN 模型預測它可能對**骨 Paget 氏病 (bone Paget disease)** 有效，但目前**沒有任何臨床試驗**，且檢索到的 5 篇文獻都是把銀當作組織染色劑，**並非治療證據**。這個預測很可能是搜尋字詞巧合造成的假象。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 骨 Paget 氏病 (bone Paget disease) |
| TxGNN 預測分數 | 0.9967 |
| 證據等級 | L5（僅有模型預測） |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。根據已知資訊，Silver 在香港以單方腐蝕棒形式上市（濃度 40% 與 95% w/w），但許可證上沒有適應症文字，無法判斷其原本療效依據。

TxGNN 給出很高的分數（0.9967），但仔細檢視支持文獻後，**找不到任何治療機轉**。這些文獻討論的是：

- 以銀染色觀察 Paget 氏病破骨細胞的核仁組織區（AgNOR）
- 骨組織的銀浸染方法
- 鎵-67 閃爍攝影與維生素 D 受體 mRNA 定量，與銀治療無關

因此，這個預測應視為資料庫中「silver」一詞出現在文獻裡所造成的人為結果，而非有生物學依據的藥物再利用訊號。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [9836854](https://pubmed.ncbi.nlm.nih.gov/9836854/) | 1998 | 組織病理研究 | Bone | 以銀染色顯示 Paget 氏病破骨細胞核內核仁組織區增加（銀為染劑，非治療） |
| [3163726](https://pubmed.ncbi.nlm.nih.gov/3163726/) | 1988 | 影像/定位研究 | J Nucl Med | 鎵-67 檰檬酸鹽在 Paget 氏病破骨細胞核的定位，與銀無關 |
| [4111887](https://pubmed.ncbi.nlm.nih.gov/4111887/) | 1972 | 組織學方法 | Stain Technology | 脫鈣前以銀染骨組織以定量類骨質 |
| [2420233](https://pubmed.ncbi.nlm.nih.gov/2420233/) | 1985 | 組織學方法 | Anat Anz | 以硝酸銀進行骨組織浸染的方法 |
| [9227338](https://pubmed.ncbi.nlm.nih.gov/9227338/) | 1997 | 分子方法 | J Pathol | 維生素 D 受體 mRNA 在組織切片的定量，與銀治療無關 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-61464 | AVOCA CAUSTIC PENCILS 40%W/W | 單一成分 | WING HING CHEMICAL CO LTD | 有效 |
| HK-63892 | AVOCA CAUSTIC PENCILS 95%W/W | 單一成分 | WING HING CHEMICAL CO LTD | 有效 |

<!-- licenses:end -->

上表所列許可證皆為單方，製造商為 WING HING CHEMICAL CO LTD。

<!-- review:begin hk-lic-20261201s-silver-1 -->

> **查核更正（2026-12-01）**：原文為「兩張許可證皆為單方、有效，製造商為 WING HING CHEMICAL CO LTD。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-silver-1 -->

---

## 安全性考量

- 另有一例長期口服膠體銀補充劑者併發急性骨髓性白血病的病例報告。這些屬於安全性警訊，而非療效證據，且僅為個案層級資料。

其餘警語、禁忌症及藥物交互作用資料，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高，但沒有臨床試驗，文獻僅涉及銀作為染色劑，缺乏任何治療機轉或療效證據，證據等級為 L5。
- 現有的銀製劑是外用腐蝕棒，與治療骨骼代謝疾病的給藥途徑和用途明顯不相容。

**若要推進需要：**
- 確認該預測是否為文獻檢索的關鍵字假象，並重新審視 TxGNN 的資料來源
- 取得許可證適應症文字與原廠仿單（警語、禁忌症）
- 取得詳細的作用機轉資料
- 需有銀（非染色用途）在骨 Paget 氏病的前臨床研究，才有重新評估的基礎。目前已有標準治療（如雙膦酸鹽類），新藥需證明相對優勢

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「兩張皆單方、有效」→「上表所列皆為單方」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

