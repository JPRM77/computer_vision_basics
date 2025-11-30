# Computer Vision Basics

Repositório dedicado ao estudo e implementação de algoritmos fundamentais de Visão Computacional utilizando Python e OpenCV.
Foco em pré-processamento de imagens, segmentação e detecção de objetos.

## Tecnologias
- Python 3.x
- OpenCV (cv2)
- NumPy

##  Projetos

### 1. Color Object Tracker (Detecção por Cor)
Algoritmo capaz de isolar e rastrear objetos baseados em sua cor utilizando o espaço de cores HSV.

**Conceitos Aplicados:**
- Conversão de Espaço de Cores (BGR -> HSV).
- Thresholding (Limiarização) com `cv2.inRange`.
- Operações Morfológicas (Erosão e Dilatação) para redução de ruído.
- Operações Bitwise para mascaramento.

**Como rodar:**
```bash
pip install -r requirements.txt
python3 01_color_tracker/color_tracker.py 
