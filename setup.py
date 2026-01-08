from setuptools import setup, find_packages

setup(
    name="fake_news_detection",
    version="0.0.1",
    author="Prasanna Kumar Reddy",
    author_email="j.prasannakumarreddy94@example.com",
    description="Fake News Detection and Media Integrity Analysis using Machine Learning",
    long_description="A machine learning project to detect fake news and analyze media integrity " \
    "using NLP techniques.",
    long_description_content_type="Fake News Detection and Media Integrity Analysis is a machine " \
    "learning based application designed to identify and classify news articles as real or fake. " \
    "The project uses Natural Language Processing techniques to analyze textual content and extract " \
    "meaningful features for classification. The system performs text preprocessing including " \
    "tokenization, stop-word removal, lemmatization, and TF-IDF vectorization to convert raw news " \
    "text into numerical features. A supervised machine learning model such as Logistic Regression "
    "is trained on labeled news data to accurately detect misinformation.  In addition to " \
    "classification, the project incorporates media integrity analysis by evaluating prediction " \
    "confidence and applying integrity thresholds to categorize news into trusted, uncertain, or" \
    " high-risk misinformation levels. This approach helps improve decision reliability and supports" \
    " responsible media consumption.  The application is implemented using Python and deployed with " \
    "Streamlit to provide an interactive user interface for real-time fake news detection.",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "numpy",
        "pandas",
        "scikit-learn",
        "nltk",
        "matplotlib",
        "seaborn",
        "flask"
    ],
    python_requires=">=3.8",
)
