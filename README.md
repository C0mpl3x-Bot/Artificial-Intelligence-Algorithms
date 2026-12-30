# Artificial Intelligence Algorithms

This repository contains two projects completed during my MSc in Artificial Intelligence. The first project explores optimisation and search algorithms. The second project makes use of a genetic algorithm to find neural network architectures and explores convolutional neural networks for image classification.

## Projects

| Project | Description | Main algorithms | Documents |
| --- | --- | --- | --- |
| [Square Root Optimisation and Tube Route Search](square-root-optimisation-and-tube-route-search/README.md) | Square-root estimation and route-finding algorithms for the London Underground. | **[Square-root estimation](square-root-optimisation-and-tube-route-search/code/sqrt_agent.py)**<br>Optimisation using absolute error and squared error.<br><br>**[Tube route search](square-root-optimisation-and-tube-route-search/code/search.py)**<br>Breadth-first search (BFS), depth-first search (DFS), uniform-cost search (UCS), UCS with a line-change penalty, and zone-guided heuristic search. | [Written coursework answers](square-root-optimisation-and-tube-route-search/square-root-optimisation-and-tube-route-search-report.pdf)<br><br>[Assignment brief](square-root-optimisation-and-tube-route-search/square-root-optimisation-and-tube-route-search-brief.pdf) |
| [Genetic Neural Architecture Search and Fashion-MNIST](genetic-neural-architecture-search-and-fashion-mnist/README.md) | Genetic search for speech classification models and a Fashion-MNIST CNN and written planning and logic exercises. | Genetic algorithm with fitness-based selection, crossover and mutation. PyTorch convolutional neural network (CNN) trained with stochastic gradient descent (SGD). | [Written coursework answers](genetic-neural-architecture-search-and-fashion-mnist/genetic-neural-architecture-search-and-fashion-mnist-report.pdf)<br><br>[Assignment brief](genetic-neural-architecture-search-and-fashion-mnist/genetic-neural-architecture-search-and-fashion-mnist-brief.pdf) |

## Setup

From the repository root, install the dependencies in a fresh Python virtual environment. This lets pip select compatible versions of PyTorch and torchvision for the Fashion-MNIST script.

```bash
python -m pip install -r requirements.txt
```

The individual project READMEs outline the data and additional setup required to run each experiment.

## Folder structure

~~~text
Artificial-Intelligence-Algorithms/
├── README.md
├── .gitignore
├── genetic-neural-architecture-search-and-fashion-mnist/
│   ├── README.md
│   ├── genetic-neural-architecture-search-and-fashion-mnist-brief.pdf
│   ├── genetic-neural-architecture-search-and-fashion-mnist-report.pdf
│   └── code/
│       ├── .gitignore
│       ├── best_cnn.pth
│       ├── best_net.pth
│       ├── best_net.py
│       ├── cnn.py
│       └── genetic.py
├── requirements.txt
└── square-root-optimisation-and-tube-route-search/
    ├── README.md
    ├── square-root-optimisation-and-tube-route-search-brief.pdf
    ├── square-root-optimisation-and-tube-route-search-report.pdf
    └── code/
        ├── .gitignore
        ├── search.py
        ├── sqrt_agent.py
        └── tubedata.csv
~~~
