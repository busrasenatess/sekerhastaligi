import tkinter as tk
from tkinter import messagebox
import pandas as pd
from sklearn.metrics import accuracy_score

def predict_diabetes(model, entries, X_test_columns, X_test, y_test):
    inputs = [float(entry.get()) for entry in entries]
    input_df = pd.DataFrame([inputs], columns=X_test_columns)  # Giriş verilerini sütun adlarıyla birlikte DataFrame'e dönüştürme
    prediction = model.predict(input_df)
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred) * 100  # Doğruluk oranını hesaplama

    if prediction == 0:
        messagebox.showinfo(title="Diabetes Prediction", message=f"Şeker hastası değilsiniz.\nGüncel Doğruluk Oranı: {accuracy:.2f}%")
    else:
        messagebox.showinfo(title="Diabetes Prediction", message=f"Üzgünüz, şeker hastasısınız.\nGüncel Doğruluk Oranı: {accuracy:.2f}%")

def create_user_interface(master, model, X_test_columns, X_test, y_test):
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

    tk.Button(frame, text="Tahmin Et", command=lambda: predict_diabetes(model, entries, X_test_columns, X_test, y_test), bg="#00509E", fg="white", font=("Arial", 12, "bold")).grid(row=len(labels), column=1, pady=20, sticky=tk.E)
