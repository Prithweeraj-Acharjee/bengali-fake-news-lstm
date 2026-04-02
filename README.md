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


---

## Tech Stack

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)

</div>

---

## Citation

If you use this work, please cite:

```bibtex
@inproceedings{rinky2025bengali,
  title={Bengali Fake News Detection: A Multi-Layered LSTM Ensemble Approach},
  author={Rinky, Susmita Roy and Tusher, Md. Mahbubur Rahman and Rahman, Md. Musfiqur and Porag, Prithweeraj Acharjee and Islam, Jahidul and Miah, Abu Saleh Musa},
  booktitle={2025 International Conference on Quantum Photonics, Artificial Intelligence, and Networking (QPAIN)},
  year={2025},
  organization={IEEE},
  doi={10.1109/QPAIN66474.2025.11171927}
}
```

---

## Authors

- Susmita Roy Rinky
- Md. Mahbubur Rahman Tusher
- Md. Musfiqur Rahman
- **Prithweeraj Acharjee Porag** - [![GitHub](https://img.shields.io/badge/GitHub-Prithweeraj--Acharjee-181717?style=flat-square&logo=github)](https://github.com/Prithweeraj-Acharjee)
- Jahidul Islam
- Abu Saleh Musa Miah (Advisor, BAUST)

---

## License

This project is open source and available under the [MIT License](LICENSE).

<div align="center">
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,50:161b22,100:1f6feb&height=100&section=footer" width="100%" />
</div>
