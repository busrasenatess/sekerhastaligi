from src.data_processing import load_and_preprocess_data
from src.model_training import train_models
from src.evaluation import evaluate_model
from src.user_interface import create_user_interface
import tkinter as tk
from sklearn.model_selection import train_test_split

if __name__ == "__main__":
    filepath = r"C:\Users\asus\OneDrive\Masaüstü\diabetes.csv"
    diabetes = load_and_preprocess_data(filepath)
    
    X = diabetes.drop(columns='Outcome')
    y = diabetes['Outcome']
    X_train, X_test, y_train, y_test = train_test_split(X, y, stratify=y, random_state=66)
    
    best_model, best_model_name = train_models(X_train, y_train, X_test, y_test)
    print(f'En iyi model: {best_model_name}')
    
    evaluate_model(best_model, X_test, y_test)

    master = tk.Tk()
    create_user_interface(master, best_model, X_test.columns, X_test, y_test)
    master.mainloop()

    master = tk.Tk()
    create_user_interface(master, best_model, X_test.columns, X_test, y_test)
    master.mainloop()

    master = tk.Tk()
    create_user_interface(master, best_model, X_test.columns, X_test, y_test)
    master.mainloop()
