---
layout: default
title: Polymyxin B Sulfate
parent: 僅模型預測 (L5)
nav_order: 846
evidence_level: L5
indication_count: 2
drugbank_id: DB00781
monitor_inn: "Polymyxin B"
predicted_indications: ["bronchitis", "laryngotracheitis"]
last_modified_at: 2026-12-22
description: "Polymyxin B Sulfate：預測新適應症為支氣管炎 (bronchitis)（證據等級 L5）。香港藥劑製品註冊：28 張（有效 28 張）"
---

# Polymyxin B Sulfate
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

## Polymyxin B Sulfate: 支氣管炎 (bronchitis)
{: .text-alpha }

## 一句話總結

Polymyxin B Sulfate 是一種多黏菌素類抗生素，目前香港有多張含此成分的複方許可證。
TxGNN 模型預測它可能對**支氣管炎 (bronchitis)** 有效，
但目前**沒有登記的臨床試驗**，文獻共 12 篇，且多為間接或前臨床研究，直接證據有限。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 支氣管炎 (bronchitis) |
| TxGNN 預測分數 | 0.9987 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 28 張／共 28 張） |
| 許可證數 | 28 張（有效 28 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Polymyxin B Sulfate 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Polymyxin B sulfate對除變形桿菌屬（Proteus）類群以外的幾乎所有革蘭氏陰性桿菌均具有殺菌作用。多黏菌素類可增加細菌細胞膜的通透性，導致細胞死亡。所有革蘭氏陽性細菌、真菌及革蘭氏陰性球菌均對polymyxin B具有抗藥性。有關FDA就此藥物認可的藥敏試驗判定標準及相關試驗方法和品質控制標準的具體資訊，請參閱：https://www.fda.gov/STIC。」英文原文："Polymyxin B sulfate has a bactericidal action against almost all gram-negative bacilli except the Proteus group. Polymyxins increase the permeability of the bacterial cell membrane leading to death of the cell. All gram-positive bacteria, fungi, and gram-negative cocci are resistant to polymyxin B. For specific information regarding susceptibility test criteria and associated test methods and quality control standards recognized by FDA for this drug, please see: https://www.fda.gov/STIC."（[DailyMed: Polymyxin B (polymyxin b sulfate) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=18daf0d1-b6f5-46f4-ab2f-01a594f3959c)，版本日期 2022-04-28；查閱日期 2026-12-22）。根據已知資訊，Polymyxin B 是陽離子脂肽類抗生素，可破壞革蘭氏陰性菌的外膜。理論上，這種作用可能適用於由多重抗藥性革蘭氏陰性菌（如綠膿桿菌、鮑氏不動桿菌）引起的細菌性氣管支氣管炎或下呼吸道感染。

文獻中確有針對「呼吸器相關氣管支氣管炎」的研究，這些研究的對象多為特定細菌感染的重症患者，與一般支氣管炎（多為病毒性或慢性發炎）並不相同。因此這個預測在機轉上只能算部分成立。

另一個需要留意的訊號：多篇文獻顯示，吸入 Polymyxin B 會造成非特異性支氣管收縮與氣道嗜酸性球聚集，常被用作支氣管激發劑或動物模型誘發劑。這是安全性警訊，而非治療證據。

由於已列出的研究中，沒有一項直接以支氣管炎作為治療適應症並證實療效，證據等級依規則定為 L5（僅模型預測層級）。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [23124906](https://pubmed.ncbi.nlm.nih.gov/23124906/) | 2013 | 世代研究 | Infection | 比較 Polymyxin B 與其他抗菌藥物治療綠膿桿菌或鮑氏不動桿菌引起的呼吸器相關肺炎與氣管支氣管炎 |
| [17350201](https://pubmed.ncbi.nlm.nih.gov/17350201/) | 2007 | 世代研究 | Diagn Microbiol Infect Dis | 19 位患者以吸入 Polymyxin B 治療多重抗藥性革蘭氏陰性菌呼吸道感染（含肺炎與氣管支氣管炎） |
| [4319158](https://pubmed.ncbi.nlm.nih.gov/4319158/) | 1970 | 前臨床/實驗 | Chest | 支氣管內給予 Polymyxin B 於慢性支氣管炎的實驗觀察 |
| [4373513](https://pubmed.ncbi.nlm.nih.gov/4373513/) | 1974 | 臨床報告 | J Kans Med Soc | 全身性 Gentamicin 搭配 Polymyxin B 噴霧治療綠膿桿菌氣管支氣管炎 |
| [231152](https://pubmed.ncbi.nlm.nih.gov/231152/) | 1979 | 臨床生理研究 | Lung | 氣喘與慢性阻塞性支氣管炎患者對吸入 Polymyxin B 的支氣管反應 |
| [2984629](https://pubmed.ncbi.nlm.nih.gov/2984629/) | 1985 | 臨床生理研究 | Orvosi Hetilap | 以 Polymyxin B 誘發氣喘與慢性支氣管炎患者的非特異性支氣管激發 |
| [4322737](https://pubmed.ncbi.nlm.nih.gov/4322737/) | 1971 | 病例報告/安全評論 | Ann Intern Med | 提醒吸入 Polymyxin B 的危險性 |
| [28441858](https://pubmed.ncbi.nlm.nih.gov/28441858/) | 2017 | 前臨床（動物） | Zhonghua Yi Xue Za Zhi | 以 Polymyxin B 建立嗜酸性支氣管炎小鼠模型 |
| [11359434](https://pubmed.ncbi.nlm.nih.gov/11359434/) | 2001 | 前臨床（動物） | Clin Exp Allergy | Polymyxin B 誘發氣道嗜酸性球聚集，降低天竺鼠支氣管反應性 |
| [8054833](https://pubmed.ncbi.nlm.nih.gov/8054833/) | 1994 | 前臨床（動物） | Clin Auton Res | 以經鼻 Polymyxin B 建立天竺鼠嗜酸性支氣管炎模型 |

## 香港上市資訊

目前香港共有 28 張含 Polymyxin B 的許可證，均為複方製劑（眼用、耳用及外用軟膏等），本地資料未記錄核准適應症文字。以下列出 5 張主要許可證：

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-02068 | TERRAMYCIN OPHTHALMIC OINT | 複方 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-16912 | MAXITROL OPHTH SUSP | 複方 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-17041 | MAXITROL OPHTH OINT | 複方 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-30056 | POLYCIN OINT | 複方 | EUROPHARM LAB CO LTD | 有效 |
| HK-37127 | POLYBAMYCIN OINTMENT | 複方 | JULIUS CHEN & COMPANY (HK) LIMITED | 有效 |

上表列出其中 5 張（共 28 張）。

<!-- licenses:end -->

## 安全性考量

- **吸入相關風險**：文獻顯示吸入 Polymyxin B 可引起支氣管收縮與氣道嗜酸性球發炎，並有專文提醒其吸入危險性。
- **一般類別風險**：Polymyxin B 全身或吸入使用，已知有腎毒性、神經毒性與支氣管痙攣的風險。

其他警語、禁忌症與藥物交互作用，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- TxGNN 分數雖高（0.9987），但沒有臨床試驗，文獻也沒有直接證實 Polymyxin B 能治療一般支氣管炎，僅有針對特定多重抗藥菌氣管支氣管炎的間接研究，並且有吸入引發支氣管收縮的安全疑慮。
- 本地許可證均為複方外用/眼耳用製劑，不能代表單一成分用於呼吸道的可行性。

**若要推進需要：**
- 補齊作用機轉資料與香港仿單的警語、禁忌症
- 釐清目標族群（例如多重抗藥性革蘭氏陰性菌引起的細菌性氣管支氣管炎，而非一般支氣管炎）
- 評估吸入劑型的可行性與支氣管收縮、腎毒性、神經毒性的風險管控
- 設計直接以支氣管炎（或明確界定的細菌性亞型）為對象的臨床研究

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Polymyxin B (polymyxin b sulfate) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=18daf0d1-b6f5-46f4-ab2f-01a594f3959c) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

