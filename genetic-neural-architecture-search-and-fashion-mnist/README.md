# Genetic Neural Architecture Search and Fashion-MNIST

- [Assignment brief](genetic-neural-architecture-search-and-fashion-mnist-brief.pdf)
- [Python implementation](code/)
- [Written coursework answers](genetic-neural-architecture-search-and-fashion-mnist-report.pdf)

## Overview

The aim of the first part of this project was to implement a genetic algorithm to find a neural network architecture that performs well on the PCVC Farsi vowel classification dataset. The second part involves designing and training a convolutional neural network on the Fashion-MNIST dataset.

Part 3 is a written planning and logic exercise. Read the brief and the written answers for that part. The scripts cover Parts 1 and 2.

## Genetic Algorithm

In order to find a suitable architecture, I represented each network using a list of hidden-layer configurations. Each configuration contains the number of neurons, activation function and dropout value for the layer.

The genetic algorithm works as follows:

- Generate an initial population of networks using a blueprint containing the permitted hyperparameters.
- Train and evaluate each network to calculate its fitness.
- Select the best-performing parents and create new architectures through crossover and mutation.
- Track the highest validation fitness across generations, then retrain the retained architecture and save its weights.

Crossover shares layer dictionaries with the parents. Mutation updates those dictionaries in place, so it can also change a parent or a previously retained architecture.

In my coursework answers, I reported 42.62% validation accuracy for a network with hidden sizes 64, 16, 16 and 64. The evaluator and saved `best_net.pth` in this folder use hidden sizes 32, 64, 32 and 32. The reported accuracy belongs to the coursework run. The evaluator prints the accuracy for the supplied weights.

## Convolutional Neural Network

For Fashion-MNIST, I implemented a CNN consisting of convolutional layers, ReLU activation functions, max pooling and fully connected layers. I trained it using stochastic gradient descent and cross-entropy loss.

The script uses the Fashion-MNIST test split as its validation set. In my coursework run, validation accuracy stayed around 89.5–91.5% from about epoch 5 onward, while training accuracy continued to increase, suggesting some overfitting.

## Files

| File | Description |
| --- | --- |
| [genetic.py](code/genetic.py) | Implementation of the genetic algorithm and neural network training. |
| [best_net.py](code/best_net.py) | Evaluates the supplied vowel classifier weights using the architecture defined in the script. |
| [cnn.py](code/cnn.py) | Trains and evaluates the convolutional neural network on Fashion-MNIST. |

## Dataset Setup

### PCVC Speech Dataset

The genetic algorithm makes use of the PCVC Speech Dataset, which contains audio samples of six different Farsi vowels.

1. Download the [PCVC Speech Dataset](https://www.kaggle.com/datasets/sabermalek/pcvcspeech) from Kaggle.
2. Extract the `.mat` files.
3. Copy the `.mat` files directly into `code/`, alongside `genetic.py` and `best_net.py`. Both scripts look for the files in their current working directory.

### Fashion-MNIST

The Fashion-MNIST dataset is downloaded automatically through torchvision when running `cnn.py`.

The PCVC files are downloaded separately from Kaggle. The saved [vowel classifier weights](code/best_net.pth) and [Fashion-MNIST CNN weights](code/best_cnn.pth) accompany the scripts.

## Running the Code

Install the Python dependencies listed in the repository's main `requirements.txt` file.

From this project folder, run `cd code`. To evaluate the saved vowel classifier with the supplied weights, run the evaluation first.

~~~bash
python best_net.py
~~~

To search for a new architecture, run the training script. It writes a new `best_net.pth`, and the selected layer sizes can differ from those in `best_net.py`.

~~~bash
python genetic.py
~~~

### Convolutional Neural Network

```bash
python cnn.py
```

The CNN trains for 30 epochs and saves the final epoch’s weights to `best_cnn.pth` after the plots close. This overwrites the supplied checkpoint.

## Folder structure

~~~text
genetic-neural-architecture-search-and-fashion-mnist/
├── README.md
├── genetic-neural-architecture-search-and-fashion-mnist-brief.pdf
├── genetic-neural-architecture-search-and-fashion-mnist-report.pdf
└── code/
    ├── .gitignore
    ├── best_cnn.pth
    ├── best_net.pth
    ├── best_net.py
    ├── cnn.py
    └── genetic.py
~~~
