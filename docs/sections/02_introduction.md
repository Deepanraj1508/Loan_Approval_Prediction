# Chapter 1: Introduction

## 1.1 Background
Financial institutions receive a large number of loan applications and must decide whether each applicant is eligible for approval. These decisions involve risk assessment: if a loan is approved for an applicant with a high risk of default, the institution may incur significant losses. Conversely, rejecting low-risk applicants reduces business growth and impacts customer satisfaction.

Traditional loan approval processes may rely heavily on manual evaluation and static rules. While rule-based checks remain important for compliance, data-driven approaches can help improve consistency and efficiency by learning patterns from historical data.

## 1.2 Problem Definition
Given historical records of loan applicants, the task is to build a model that predicts loan status:

- **Y**: Loan is likely to be approved  
- **N**: Loan is likely to be rejected

The prediction should be reproducible and deployable. The system must ensure that data preprocessing used during training is identical to the preprocessing used during real-time inference.

## 1.3 Objectives
The main objectives of this project are:

- Build an end-to-end ML pipeline for loan approval prediction.
- Perform reliable preprocessing (handling missing values, scaling numeric features, encoding categorical features).
- Train a classification model and evaluate it with meaningful metrics.
- Save trained artifacts for reuse in production-like inference.
- Deploy the model as a REST API.
- Provide a minimal web interface for end-user testing.

## 1.4 Scope
This project focuses on:

- Binary classification (Approved/Not Approved)
- Tabular input features (categorical + numeric)
- Training with a standard supervised learning approach
- Simple deployment architecture suitable for local execution or lightweight hosting

Out of scope:

- Full credit scoring / default probability modeling
- Advanced feature engineering requiring external data sources
- Production-grade authentication/authorization and monitoring stacks

## 1.5 System Overview
The system is organized into three main parts:

- **Training module (`src/`)**: Loads data, validates columns, builds sklearn Pipeline, trains and evaluates, and writes artifacts to `artifacts/`.
- **Inference API (`api/`)**: Loads `artifacts/model.joblib` and exposes `/health` and `/predict`.
- **Web UI (`ui/`)**: Minimal HTML/CSS/JS form served by the API that posts inputs to `/predict` and renders a user-friendly result.

## 1.6 Benefits
- Faster decision support with consistent rules learned from data.
- Reduced manual effort for preliminary screening.
- A reusable template demonstrating training → deployment → UI testing.

