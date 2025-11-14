# 🤖 Sentiment Analyzer — Hugging Face Transformers

A lightweight AI-powered sentiment analysis tool using a pretrained Transformer model from Hugging Face.  
This project classifies text as **POSITIVE** or **NEGATIVE** with a confidence score using only a few lines of code — thanks to modern NLP pipelines.

---

## 📌 Project Overview

This project demonstrates how to:

- Use Hugging Face’s `transformers` library  
- Load a pretrained Transformer model (DistilBERT-based)  
- Run **sentiment inference** on any text  
- Build a simple, interactive command-line AI tool  

This is a perfect introductory NLP/AI project for portfolios and internship applications.

---

## 🧠 How It Works

1. The program loads a pretrained model via:

   ```python
   from transformers import pipeline
   sentiment = pipeline("sentiment-analysis")