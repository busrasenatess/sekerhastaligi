import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score, roc_curve, roc_auc_score, precision_recall_curve
import pandas as pd

def evaluate_model(model, X_test, y_test):
    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:, 1]
    print(f"Doğruluk Oranı: {accuracy_score(y_test, y_pred)}")
    print(f"Karışıklık Matrisi:\n{confusion_matrix(y_test, y_pred)}")
    print(f"Sınıflandırma Raporu:\n{classification_report(y_test, y_pred)}")

    # Karışıklık Matrisi Görselleştirme
    plt.figure(figsize=(10, 7))
    sns.heatmap(confusion_matrix(y_test, y_pred), annot=True, fmt="d", cmap="coolwarm", cbar=False, linewidths=.5, linecolor='black')
    plt.title('Karışıklık Matrisi', fontsize=20)
    plt.ylabel('Gerçek Etiket', fontsize=15)
    plt.xlabel('Tahmin Edilen Etiket', fontsize=15)
    plt.xticks(fontsize=12)
    plt.yticks(fontsize=12)
    plt.show()

    # Sınıflandırma Raporu Metrikleri Görselleştirme
    report = classification_report(y_test, y_pred, output_dict=True)
    df_report = pd.DataFrame(report).transpose()
    metrics = ['precision', 'recall', 'f1-score']
    df_report[metrics].iloc[:-1].plot(kind='bar', figsize=(12, 8), color=['#5DADE2', '#48C9B0', '#F4D03F'])
    plt.title('Sınıflandırma Raporu Metrikleri', fontsize=20)
    plt.xlabel('Sınıflar', fontsize=15)
    plt.ylabel('Metrik Skoru', fontsize=15)
    plt.xticks(rotation=0, fontsize=12)
    plt.yticks(fontsize=12)
    plt.legend(loc='lower right', fontsize=12)
    plt.grid(axis='y', linestyle='--', linewidth=0.7)
    plt.show()

    # ROC Eğrisi
    fpr, tpr, _ = roc_curve(y_test, y_prob)
    auc = roc_auc_score(y_test, y_prob)
    plt.figure(figsize=(8, 6))
    plt.plot(fpr, tpr, label=f'AUC = {auc:.2f}')
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.title('ROC Eğrisi')
    plt.legend()
    plt.show()

    # Precision-Recall Eğrisi
    precision, recall, _ = precision_recall_curve(y_test, y_prob)
    plt.figure(figsize=(8, 6))
    plt.plot(recall, precision, marker='.')
    plt.xlabel('Recall')
    plt.ylabel('Precision')
    plt.title('Precision-Recall Eğrisi')
    plt.show()
