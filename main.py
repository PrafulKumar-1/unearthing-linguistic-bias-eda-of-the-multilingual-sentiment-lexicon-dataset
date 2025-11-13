import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import ttest_ind

# Synthetic data generation (replace with actual data loading if available)
data = {
    'word': ['happy', 'joyful', 'sad', 'depressed', 'gato', 'perro', 'contento', 'triste'],
    'language': ['en', 'en', 'en', 'en', 'es', 'es', 'es', 'es'],
    'sentiment_score': [0.8, 0.9, -0.7, -0.85, 0.75, 0.6, -0.65, -0.7],
    'frequency': [1000, 500, 900, 450, 600, 700, 550, 650]
}
df = pd.DataFrame(data)

# EDA Section

# 1. Descriptive Statistics
print("Descriptive Statistics:\n", df.describe())

# 2. Sentiment Score Distribution
plt.figure(figsize=(8, 6))
sns.histplot(df['sentiment_score'], kde=True)
plt.title('Distribution of Sentiment Scores')
plt.xlabel('Sentiment Score')
plt.ylabel('Frequency')
plt.show()

# 3. Sentiment Score by Language
plt.figure(figsize=(8, 6))
sns.boxplot(x='language', y='sentiment_score', data=df)
plt.title('Sentiment Scores by Language')
plt.xlabel('Language')
plt.ylabel('Sentiment Score')
plt.show()

# 4. Frequency vs. Sentiment Score
plt.figure(figsize=(8, 6))
sns.scatterplot(x='frequency', y='sentiment_score', hue='language', data=df)
plt.title('Frequency vs. Sentiment Score')
plt.xlabel('Frequency')
plt.ylabel('Sentiment Score')
plt.show()

# 5. Language-Specific Analysis (Example: English vs. Spanish)
en_scores = df[df['language'] == 'en']['sentiment_score']
es_scores = df[df['language'] == 'es']['sentiment_score']

# Check if there are at least two samples in each group for t-test
if len(en_scores) >= 2 and len(es_scores) >= 2:
    t_statistic, p_value = ttest_ind(en_scores, es_scores)
    print(f"T-test between English and Spanish sentiment scores:")
    print(f"T-statistic: {t_statistic}, P-value: {p_value}")

    if p_value < 0.05:
        print("The difference in sentiment scores between English and Spanish is statistically significant.")
    else:
        print("The difference in sentiment scores between English and Spanish is not statistically significant.")
else:
    print("Not enough data to perform t-test. Need at least two samples per group.")

# 6. Correlation Analysis (if applicable - requires numerical features)
correlation = df[['sentiment_score', 'frequency']].corr()
print("\nCorrelation Matrix:\n", correlation)

sns.heatmap(correlation, annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.show()