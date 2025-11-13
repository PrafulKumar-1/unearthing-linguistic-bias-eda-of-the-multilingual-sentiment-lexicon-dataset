```markdown
# Unearthing Linguistic Bias: EDA of the "Multilingual Sentiment Lexicon" Dataset

## Overview

This project performs Exploratory Data Analysis (EDA) on a novel multilingual sentiment lexicon. The primary goal is to identify and analyze potential biases present within the lexicon. This lexicon is constructed based on word embedding distances and offers a unique perspective on sentiment across multiple languages. By examining the distribution of sentiment scores, the relationships between languages, and other relevant features, we aim to uncover any inherent biases that might exist within the dataset and its underlying methodology.

## How to Run

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd <repository_directory>
    ```

2.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the main script:**
    ```bash
    python main.py
    ```

## Example Output

The `main.py` script will generate various visualizations and statistical analyses to help understand the dataset.  Expect to see outputs such as:

*   Histograms of sentiment scores for each language.
*   Scatter plots comparing sentiment scores between different languages.
*   Statistical summaries of sentiment score distributions (mean, standard deviation, etc.).
*   Visualizations highlighting potential biases related to specific word categories or languages.

The specific output format (e.g., saved images, printed tables) will be determined by the implementation within `main.py`. Consult the script's documentation or code for more detailed information on the specific analyses performed and outputs generated.
```