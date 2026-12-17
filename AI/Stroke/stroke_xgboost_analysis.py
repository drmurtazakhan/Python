# stroke_xgboost_analysis.py
# Modular Exploratory Data Analysis (EDA) and Cost-Sensitive XGBoost Pipeline
# for Stroke Prediction on stroke-data.csv (5,110 records, binary target: stroke).

import os
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import xgboost as xgb
from xgboost import XGBClassifier

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OrdinalEncoder
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    roc_auc_score,
    roc_curve,
    auc,
    average_precision_score,
    precision_recall_curve,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

# Suppress non-critical runtime/convergence warnings for cleaner console output
warnings.filterwarnings("ignore")


# ==============================================================================
# MODULE 1: CONFIGURATION & ENVIRONMENT SETUP
# ==============================================================================
def configure_environment():
    """
    Sets up file paths, modeling hyperparameters, and clean plotting defaults
    in one central place so settings stay consistent across the entire script.
    """
    config = {
        # Update this path to match your local folder if running outside the current directory
        "data_path": "stroke-data.csv",
        # CSV export path to keep manuscript numbers synchronized with script output
        "metrics_csv_path": "stroke_metrics_summary.csv",
        # Reproducibility seed for train/validation/test splits and model training
        "random_state": 6,
        # Moderate weight tested alongside baseline (1.0) and full imbalance weight (~19.52)
        "moderate_weight": 5.0,
        # XGBoost tree and learning parameters
        "n_estimators": 400,          # Maximum number of boosting trees to build
        "max_depth": 3,               # Shallow depth (3) to limit overfitting on ~5,110 rows
        "learning_rate": 0.1,         # Step shrinkage applied to each tree's contribution
        "eval_metric": "error",       # Classification error rate monitored on validation set
        "dpi": 300,                   # High resolution (300 DPI) suitable for journal figures
    }

    # Apply consistent visual styling across matplotlib/seaborn charts
    plt.style.use("fivethirtyeight")
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", 140)
    return config


# ==============================================================================
# MODULE 2: DATA LOADING & EDA SUMMARIES
# ==============================================================================
def load_and_inspect_data(data_path):
    """
    Loads stroke-data.csv and prints dataset structure, missing values,
    descriptive statistics, and key subgroup distributions (target, BMI missingness,
    age > 65, and categorical breakdowns).
    """
    df = pd.read_csv(data_path)
    total_samples, total_features = df.shape

    print("\n================ 1. DATASET OVERVIEW ================")
    print(f"Total Samples: {total_samples} | Total Columns: {total_features}")
    print("\nFirst 5 rows:")
    print(df.head())

    print("\nData types and non-null counts:")
    df.info()

    print("\nMissing values per column:")
    print(df.isnull().sum())

    print("\nDescriptive statistics (numerical columns):")
    print(df.describe().T)

    # Target variable ('stroke') counts and percentages
    stroke_counts = df["stroke"].value_counts().sort_index()
    df_stroke = pd.DataFrame({
        "stroke": stroke_counts.index.astype(str),
        "count": stroke_counts.values,
        "percent": np.round((stroke_counts.values / total_samples) * 100, 2)
    })
    print("\nTarget ('stroke') distribution:")
    print(df_stroke.to_string(index=False))

    # Compare stroke prevalence when BMI is present vs. missing (NaN)
    bmi_missing_summary = (
        df.groupby(df["bmi"].isna(), dropna=False)["stroke"]
        .agg(
            total_rows="count",
            stroke_cases="sum",
            stroke_rate_pct=lambda s: round(s.mean() * 100, 2)
        )
        .reset_index()
        .rename(columns={"bmi": "bmi_is_missing"})
    )
    print("\nStroke rate by BMI missingness:")
    print(bmi_missing_summary.to_string(index=False))

    # Age threshold (> 65 vs. <= 65) stroke breakdown
    for label, mask in [
        ("Age <= 65", df["age"] <= 65),
        ("Age > 65", df["age"] > 65)
    ]:
        sub = df[mask]
        sub_pos = int((sub["stroke"] == 1).sum())
        sub_pct_all = (len(sub) / total_samples) * 100
        sub_pct_stroke = (sub_pos / len(sub) * 100) if len(sub) > 0 else 0.0
        print(
            f"{label}: {len(sub)} / {total_samples} ({sub_pct_all:.2f}%) | "
            f"Stroke cases: {sub_pos} ({sub_pct_stroke:.2f}% within group)"
        )

    # Categorical column counts and stroke rates
    cat_cols = ["gender", "hypertension", "heart_disease", "ever_married", "work_type", "Residence_type", "smoking_status"]
    for col in cat_cols:
        summary = (
            df.groupby(col, dropna=False)["stroke"]
            .agg(
                count="count",
                pct_of_data=lambda s: round(len(s) / total_samples * 100, 2),
                stroke_cases="sum",
                stroke_rate_pct=lambda s: round(s.mean() * 100, 2)
            )
            .reset_index()
        )
        print(f"\nBreakdown for '{col}':")
        print(summary.to_string(index=False))

    return df


def generate_eda_figures(df, dpi=300):
    """
    Generates and saves high-resolution EDA plots:
    - stroke_distribution_target.png (bar + pie chart of stroke target)
    - stroke_distribution_categoricals.png (key categorical counts)
    - stroke_density_numericals_10bins.png (10-bin density histograms + KDE for continuous variables)
    """
    # 1. Target distribution (bar + pie)
    stroke_counts = df["stroke"].value_counts().sort_index()
    fig, axes = plt.subplots(1, 2, figsize=(10, 5))
    sns.barplot(x=stroke_counts.index.astype(str), y=stroke_counts.values, ax=axes[0], palette="Blues_d")
    axes[0].set_title("Stroke Count (0 = No, 1 = Yes)")
    axes[0].set_xlabel("stroke")
    axes[0].set_ylabel("Count")

    axes[1].pie(
        stroke_counts.values,
        labels=[f"No Stroke ({idx})" if idx == 0 else f"Stroke ({idx})" for idx in stroke_counts.index],
        autopct="%1.2f%%",
        startangle=90
    )
    axes[1].set_title("Stroke Proportion (%)")
    plt.tight_layout()
    plt.savefig("stroke_distribution_target.png", dpi=dpi)
    plt.close(fig)

    # 2. Key categorical distributions (smoking_status and work_type)
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    smoking_counts = df["smoking_status"].value_counts()
    sns.barplot(x=smoking_counts.index, y=smoking_counts.values, ax=axes[0], palette="viridis")
    axes[0].set_title("Smoking Status Distribution")
    axes[0].set_xlabel("smoking_status")
    axes[0].set_ylabel("Count")
    axes[0].tick_params(axis="x", rotation=25)

    work_counts = df["work_type"].value_counts()
    sns.barplot(x=work_counts.index, y=work_counts.values, ax=axes[1], palette="magma")
    axes[1].set_title("Work Type Distribution")
    axes[1].set_xlabel("work_type")
    axes[1].set_ylabel("Count")
    axes[1].tick_params(axis="x", rotation=25)
    plt.tight_layout()
    plt.savefig("stroke_distribution_categoricals.png", dpi=dpi)
    plt.close(fig)

    # 3. 10-bin density histograms with KDE for continuous numerical attributes
    num_cols = ["age", "avg_glucose_level", "bmi"]
    fig, axes = plt.subplots(1, 3, figsize=(16, 5))
    for ax, col in zip(axes, num_cols):
        series = df[col].dropna()
        bin_edges = np.linspace(series.min(), series.max(), 11)  # 10 bins => 11 edges
        sns.histplot(
            series,
            bins=bin_edges,
            kde=True,
            stat="density",
            color="skyblue",
            edgecolor="black",
            linewidth=1.1,
            line_kws={"color": "darkorange", "linewidth": 2.0},
            ax=ax
        )
        ax.set_xticks(bin_edges)
        ax.set_xticklabels([f"{val:.1f}" if col == "bmi" else f"{val:.0f}" for val in bin_edges], rotation=35, fontsize=9)
        ax.set_title(f"{col} (10 Bins)")
        ax.set_xlabel(col)
        ax.set_ylabel("Density")
    plt.tight_layout()
    plt.savefig("stroke_density_numericals_10bins.png", dpi=dpi)
    plt.close(fig)


# ==============================================================================
# MODULE 3: LEAK-FREE PREPROCESSING & STRATIFIED SPLIT
# ==============================================================================
def preprocess_and_split(df, random_state=6):
    """
    1. Drops 'id' so the model cannot memorize record IDs.
    2. Creates 'bmi_missing' (0/1) binary indicator before imputation.
    3. Splits data into 70% Train, 10% Validation, and 20% Test sets using stratification.
    4. Imputes missing 'bmi' using the training-set median ONLY (prevents data leakage).
    5. Encodes categorical columns via OrdinalEncoder fitted ONLY on X_train.
    """
    data = df.copy()

    # Drop identifier column
    if "id" in data.columns:
        data = data.drop(columns=["id"])

    # Binary indicator capturing whether BMI was originally missing (1) or observed (0)
    data["bmi_missing"] = data["bmi"].isna().astype(int)

    # Separate predictors (X) and binary target (y)
    X = data.drop(columns=["stroke"])
    y = data["stroke"].astype(int)

    # Step A: Hold out 20% untouched test set (~1,022 rows; ~50 positive cases)
    X_temp, X_test, y_temp, y_test = train_test_split(
        X, y,
        test_size=0.20,
        random_state=random_state,
        stratify=y
    )

    # Step B: Split remaining 80% into 70% train (~3,577 rows) and 10% validation (~511 rows)
    # Note: 0.125 of 0.80 equals 0.10 of the full dataset
    X_train, X_val, y_train, y_val = train_test_split(
        X_temp, y_temp,
        test_size=0.125,
        random_state=random_state,
        stratify=y_temp
    )

    # Fit median BMI strictly on X_train to prevent leakage into validation/test
    bmi_median_train = X_train["bmi"].median()
    for split_df in (X_train, X_val, X_test):
        split_df["bmi"] = split_df["bmi"].fillna(bmi_median_train)

    # Fit OrdinalEncoder strictly on X_train; handle_unknown avoids errors on unseen rare values
    cat_cols = ["gender", "ever_married", "work_type", "Residence_type", "smoking_status"]
    encoder = OrdinalEncoder(handle_unknown="use_encoded_value", unknown_value=-1)
    X_train[cat_cols] = encoder.fit_transform(X_train[cat_cols])
    X_val[cat_cols] = encoder.transform(X_val[cat_cols])
    X_test[cat_cols] = encoder.transform(X_test[cat_cols])

    print("\n================ 2. SPLIT & PREPROCESSING SUMMARY ================")
    print(f"Train set:      {len(X_train)} rows (stroke=1: {int(y_train.sum())})")
    print(f"Validation set: {len(X_val)} rows (stroke=1: {int(y_val.sum())})")
    print(f"Test set:       {len(X_test)} rows (stroke=1: {int(y_test.sum())})")
    print(f"Training median BMI used for imputation: {bmi_median_train:.2f}")

    return X_train, X_val, X_test, y_train, y_val, y_test


# ==============================================================================
# MODULE 4: MODEL TRAINING, IMBALANCE COMPARISON & CSV EXPORT
# ==============================================================================
def train_and_evaluate_models(X_train, X_val, X_test, y_train, y_val, y_test, config):
    """
    Trains XGBoost classifiers across three class-weight settings:
      1. Baseline (scale_pos_weight = 1.0)
      2. Moderate weight (scale_pos_weight = config['moderate_weight'], e.g., 5.0)
      3. Full imbalance ratio (negatives / positives computed from y_train, ~19.56)

    Evaluates on the untouched test set (X_test, y_test), prints a formatted
    comparison table, exports metrics to CSV, and returns trained models + predictions.
    """
    neg_train = int((y_train == 0).sum())
    pos_train = int((y_train == 1).sum())
    full_imbalance_weight = round(neg_train / pos_train, 4)

    weight_configs = [
        ("Baseline (w=1.0)", 1.0),
        (f"Moderate (w={config['moderate_weight']})", float(config["moderate_weight"])),
        (f"Full Ratio (w={round(full_imbalance_weight, 2)})", full_imbalance_weight),
    ]

    trained_models = {}
    test_outputs = {}
    summary_rows = []

    print("\n================ 3. MODEL TRAINING & TEST EVALUATION ================")
    for label, weight in weight_configs:
        clf = XGBClassifier(
            n_estimators=config["n_estimators"],          # Number of boosting rounds (trees)
            max_depth=config["max_depth"],                # Max depth per decision tree
            learning_rate=config["learning_rate"],        # Shrinkage rate per tree
            scale_pos_weight=weight,                      # Weight multiplier on positive class (stroke=1)
            eval_metric=config["eval_metric"],            # Metric tracked on validation set
            random_state=config["random_state"],            # Seed for reproducibility
            n_jobs=-1                                     # Use available CPU cores
        )

        # Monitor performance on validation set while keeping X_test untouched
        clf.fit(
            X_train,
            y_train,
            eval_set=[(X_val, y_val)],
            verbose=False
        )

        # Predict class labels (default 0.50 cutoff) and class-1 probabilities on test set
        y_pred = clf.predict(X_test)
        y_proba = clf.predict_proba(X_test)[:, 1]
        cm = confusion_matrix(y_test, y_pred)

        # Compute requested evaluation metrics
        acc_pct = round(accuracy_score(y_test, y_pred) * 100, 2)
        prec = round(precision_score(y_test, y_pred, zero_division=0), 4)
        rec = round(recall_score(y_test, y_pred, zero_division=0), 4)
        f1 = round(f1_score(y_test, y_pred, zero_division=0), 4)
        roc_auc = round(roc_auc_score(y_test, y_proba), 4)
        pr_auc = round(average_precision_score(y_test, y_proba), 4)
        fn_count = int(cm[1, 0])
        fp_count = int(cm[0, 1])
        tp_count = int(cm[1, 1])
        tn_count = int(cm[0, 0])

        summary_rows.append({
            "Model / Weight": label,
            "scale_pos_weight": round(weight, 4),
            "Accuracy (%)": acc_pct,
            "Precision (Class 1)": prec,
            "Recall (Class 1)": rec,
            "F1-Score (Class 1)": f1,
            "ROC-AUC": roc_auc,
            "PR-AUC": pr_auc,
            "False Negatives": fn_count,
            "False Positives": fp_count,
            "True Positives": tp_count,
            "True Negatives": tn_count
        })

        trained_models[label] = clf
        test_outputs[label] = {
            "y_pred": y_pred,
            "y_proba": y_proba,
            "cm": cm
        }

        print(f"\n--- {label} | Confusion Matrix (rows=true, cols=pred) ---")
        print(cm)
        print(classification_report(y_test, y_pred, digits=4, zero_division=0))

    metrics_df = pd.DataFrame(summary_rows)
    metrics_df.to_csv(config["metrics_csv_path"], index=False)

    print("\n================ 4. SUMMARY METRICS TABLE (TEST SET) ================")
    print(metrics_df.to_string(index=False))
    print(f"\nSaved metrics table to: {config['metrics_csv_path']}")

    return trained_models, test_outputs, metrics_df


# ==============================================================================
# MODULE 5: DIAGNOSTIC & RESULT VISUALIZATIONS
# ==============================================================================
def generate_model_figures(trained_models, test_outputs, y_test, config):
    """
    Saves diagnostic and evaluation plots for the moderate-weight model:
    - stroke_validation_error.png
    - stroke_feature_importance.png
    - stroke_confusion_matrix.png
    - stroke_roc_and_pr_curves.png
    """
    dpi = config["dpi"]
    moderate_label = f"Moderate (w={config['moderate_weight']})"
    mod_model = trained_models[moderate_label]
    mod_out = test_outputs[moderate_label]

    # 1. Validation error across boosting rounds
    evals = mod_model.evals_result()
    val_errors = evals["validation_0"][config["eval_metric"]]
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(range(len(val_errors)), val_errors, color="crimson", linewidth=2, label="Validation Error")
    ax.set_title(f"Validation Error Over Trees ({moderate_label})")
    ax.set_xlabel("Number of Trees (n_estimators)")
    ax.set_ylabel("Error Rate")
    ax.legend()
    plt.tight_layout()
    plt.savefig("stroke_validation_error.png", dpi=dpi)
    plt.close(fig)

    # 2. Feature importance (split count / F-score)
    fig, ax = plt.subplots(figsize=(10, 6))
    xgb.plot_importance(mod_model, ax=ax, importance_type="weight", title=f"Feature Importance ({moderate_label})")
    plt.tight_layout()
    plt.savefig("stroke_feature_importance.png", dpi=dpi)
    plt.close(fig)

    # 3. Confusion matrix heatmap on test set
    cm = mod_out["cm"]
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        cbar=False,
        xticklabels=["No Stroke (0)", "Stroke (1)"],
        yticklabels=["No Stroke (0)", "Stroke (1)"],
        ax=ax
    )
    ax.set_title(f"Confusion Matrix ({moderate_label})")
    ax.set_xlabel("Predicted Label")
    ax.set_ylabel("True Label")
    plt.tight_layout()
    plt.savefig("stroke_confusion_matrix.png", dpi=dpi)
    plt.close(fig)

    # 4. Side-by-side ROC and Precision-Recall curves comparing all weight settings
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    for label, out in test_outputs.items():
        y_proba = out["y_proba"]

        fpr, tpr, _ = roc_curve(y_test, y_proba)
        roc_val = auc(fpr, tpr)
        axes[0].plot(fpr, tpr, lw=2, label=f"{label} (AUC={roc_val:.4f})")

        prec_curve, rec_curve, _ = precision_recall_curve(y_test, y_proba)
        pr_val = average_precision_score(y_test, y_proba)
        axes[1].plot(rec_curve, prec_curve, lw=2, label=f"{label} (AP={pr_val:.4f})")

    axes[0].plot([0, 1], [0, 1], "k--", lw=1.2)
    axes[0].set_title("ROC Curves (Unseen Test Set)")
    axes[0].set_xlabel("False Positive Rate")
    axes[0].set_ylabel("True Positive Rate (Recall)")
    axes[0].legend(loc="lower right", fontsize=9)

    axes[1].set_title("Precision-Recall Curves (Unseen Test Set)")
    axes[1].set_xlabel("Recall (Sensitivity)")
    axes[1].set_ylabel("Precision")
    axes[1].legend(loc="upper right", fontsize=9)

    plt.tight_layout()
    plt.savefig("stroke_roc_and_pr_curves.png", dpi=dpi)
    plt.close(fig)


# ==============================================================================
# MODULE 6: MAIN EXECUTION ENTRY POINT
# ==============================================================================
def main():
    config = configure_environment()
    df = load_and_inspect_data(config["data_path"])
    generate_eda_figures(df, dpi=config["dpi"])

    X_train, X_val, X_test, y_train, y_val, y_test = preprocess_and_split(
        df,
        random_state=config["random_state"]
    )

    trained_models, test_outputs, _ = train_and_evaluate_models(
        X_train, X_val, X_test,
        y_train, y_val, y_test,
        config
    )

    generate_model_figures(trained_models, test_outputs, y_test, config)
    print("\nPipeline completed successfully.")


if __name__ == "__main__":
    main()
