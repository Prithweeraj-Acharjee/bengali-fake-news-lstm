<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,50:161b22,100:1f6feb&height=200&section=header&text=Bengali%20Fake%20News%20Detection&fontSize=34&fontColor=ffffff&animation=fadeIn&fontAlignY=35&desc=A%20Multi-Layered%20LSTM%20Ensemble%20Approach&descSize=16&descAlignY=55" width="100%" />

[![IEEE Xplore](https://img.shields.io/badge/IEEE_Xplore-Published-00629B?style=for-the-badge&logo=ieee&logoColor=white)](https://ieeexplore.ieee.org/abstract/document/11171927)
[![DOI](https://img.shields.io/badge/DOI-10.1109%2FQPAIN66474.2025.11171927-blue?style=for-the-badge)](https://doi.org/10.1109/QPAIN66474.2025.11171927)
[![Citations](https://img.shields.io/badge/Citations-1-green?style=for-the-badge)]()

</div>

---

## Abstract

Misinformation in mainstream Bangladeshi journalism poses a significant threat to public trust. This paper presents a **Multi-Layered LSTM Ensemble** approach for detecting fake news in Bengali language content. By analyzing content from credible Bangladeshi news sources, our ensemble model achieves an **accuracy of 82.43%**, proposing a novel direction for distinguishing authentic from fabricated news in low-resource languages.


---

## Methodology

### Data Collection
- Curated corpus from credible Bangladeshi news sources
- Balanced dataset of authentic and fabricated news articles
- Bengali text preprocessing with custom tokenization pipeline

### Model Architecture

```
Input (Bengali Text)
       |
  Tokenization + Embedding
       |
  LSTM Layer 1 (128 units)
       |
  LSTM Layer 2 (64 units)
       |
  LSTM Layer 3 (32 units)
       |
  Ensemble Aggregation
       |
  Dense + Softmax
       |
  Output (Real / Fake)
```

### Ensemble Strategy
Multiple LSTM models trained with different initializations and hyperparameters, with predictions aggregated through weighted voting to improve robustness and reduce variance.

---

## Results

| Metric | Score |
|--------|-------|
| **Accuracy** | **82.43%** |
| Precision | 81.2% |
| Recall | 83.1% |
| F1-Score | 82.1% |
