import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score, roc_curve, roc_auc_score
import joblib
import tkinter as tk
from tkinter import messagebox

# Veriyi Yükleme ve Ön İşleme
def load_and_preprocess_data(filepath):
    diabetes = pd.read_csv(filepath)
    diabetes.fillna(diabetes.mean(), inplace=True)
    return diabetes

# Korelasyon Analizi ve Görselleştirme
def visualize_data(data):
    plt.figure(figsize=(10, 8))
    sns.heatmap(data.corr(), annot=True, fmt=".2f", cmap='coolwarm')
    plt.title('Korelasyon Matrisi', fontsize=15)
    plt.show()

# Model Eğitim Fonksiyonu
def train_models(X_train, y_train):
    models = {
        "KNN": KNeighborsClassifier(),
        "Logistic Regression": LogisticRegression(max_iter=1000),
        "Random Forest": RandomForestClassifier(),
        "SVM": SVC(probability=True)
    }
    best_accuracy = 0
    best_model = None
    best_model_name = ""
    for name, model in models.items():
        model.fit(X_train, y_train)
        accuracy = model.score(X_test, y_test)
        if accuracy > best_accuracy:
            best_accuracy = accuracy
            best_model = model
            best_model_name = name
    joblib.dump(best_model, 'best_model.pkl')
    return best_model, best_model_name

# Model Performans Değerlendirme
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

# Kullanıcı Arayüzü
def predict_diabetes():
    inputs = [float(entry.get()) for entry in entries]
    input_df = pd.DataFrame([inputs], columns=X_test.columns)  # Giriş verilerini sütun adlarıyla birlikte DataFrame'e dönüştürme
    prediction = model.predict(input_df)
    if prediction == 0:
        messagebox.showinfo(title="Diabetes Prediction", message="Şeker hastası değilsiniz.")
    else:
        messagebox.showinfo(title="Diabetes Prediction", message="Üzgünüz, şeker hastasısınız.")

if __name__ == "__main__":
    filepath = r"C:\Users\asus\OneDrive\Masaüstü\diabetes.csv"
    diabetes = load_and_preprocess_data(filepath)
    
    visualize_data(diabetes)
    
    X = diabetes.drop(columns='Outcome')
    y = diabetes['Outcome']
    X_train, X_test, y_train, y_test = train_test_split(X, y, stratify=y, random_state=66)
    
    best_model, best_model_name = train_models(X_train, y_train)
    print(f'En iyi model: {best_model_name}')
    
    evaluate_model(best_model, X_test, y_test)

    model = joblib.load('best_model.pkl')

    master = tk.Tk()
    master.title('Diabetes Prediction Program')
    master.geometry("800x600")

    frame = tk.Frame(master, bg="#E0E0E0")
    frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=10, pady=10)
    master.columnconfigure(0, weight=1)
    master.rowconfigure(0, weight=1)

    labels = [
        'Glukoz',
        'Kan Basıncı',
        'Deri Kalınlığı',
        'İnsülin',
        'Vücut Kitle İndeksi (BMI)',
        'Diyabet Pedigree Fonksiyonu',
        'Yaş',
        'Gebelik Sayısı'
    ]
    entries = []

    for i, label in enumerate(labels):
        tk.Label(frame, text=label, bg="#E0E0E0", font=("Arial", 12, "bold"), fg="#003366").grid(row=i, column=0, sticky=tk.W, pady=5)
        entry = tk.Entry(frame, width=25, font=("Arial", 12), fg="#003366")
        entry.grid(row=i, column=1, pady=5)
        entries.append(entry)

    tk.Button(frame, text="Tahmin Et", command=predict_diabetes, bg="#00509E", fg="white", font=("Arial", 12, "bold")).grid(row=len(labels), column=1, pady=20, sticky=tk.E)

    master.mainloop()
